
import torch
import torch.nn as nn
import torch.nn.functional as F
from rdkit import Chem
from rdkit.Chem import BRICS

'''BRICS算法分割smiles官能团'''
def decompose_molecule(smiles):
    """
    对输入的 SMILES 分子字符串执行 BRICS 分解，返回子结构 SMILES 列表。
    """
    mol = Chem.MolFromSmiles(smiles)
    fragments = BRICS.BRICSDecompose(mol)
    return list(fragments)


'''
实现 GAT 注意力机制，用于 intra-view 和 inter-view 表征学习；
'''
class GraphAttentionLayer(nn.Module):
    def __init__(self, in_features, out_features, dropout=0.0, alpha=0.2):
        super(GraphAttentionLayer, self).__init__()
        self.in_features = in_features
        self.out_features = out_features
        self.W = nn.Linear(in_features, out_features, bias=False)
        self.a = nn.Linear(2 * out_features, 1, bias=False)
        self.leakyrelu = nn.LeakyReLU(alpha)
        self.dropout = nn.Dropout(dropout)

    def forward(self, h, adj):
        Wh = self.W(h)  # shape: (N, out_features)
        N = Wh.size(0)

        a_input = torch.cat([
            Wh.repeat(1, N).view(N * N, -1),
            Wh.repeat(N, 1)
        ], dim=1).view(N, -1, 2 * self.out_features)

        e = self.leakyrelu(self.a(a_input).squeeze(2))
        zero_vec = -9e15 * torch.ones_like(e)
        attention = torch.where(adj > 0, e, zero_vec)
        attention = F.softmax(attention, dim=1)
        attention = self.dropout(attention)

        h_prime = torch.matmul(attention, Wh)
        return F.elu(h_prime)
'''
对单药物图进行 intra-view 聚合，同时构造 bipartite inter-view 表达，并融合更新节点表示。
'''
class DSNEncoder(nn.Module):
    def __init__(self, in_dim, hidden_dim):
        super(DSNEncoder, self).__init__()
        self.intra_gat = GraphAttentionLayer(in_dim, hidden_dim)
        self.inter_gat = GraphAttentionLayer(in_dim, hidden_dim)
        self.mlp = nn.Sequential(
            nn.Linear(2 * hidden_dim, hidden_dim),
            nn.ReLU()
        )

    def forward(self, h_i, adj_i, h_j, adj_j, inter_adj):
        # intra-view
        h_i_intra = self.intra_gat(h_i, adj_i)
        h_j_intra = self.intra_gat(h_j, adj_j)

        # inter-view
        h_i_inter = self.inter_gat(h_i, inter_adj)
        h_j_inter = self.inter_gat(h_j, inter_adj.transpose(0, 1))

        # merge intra- and inter-view
        h_i_out = self.mlp(torch.cat([h_i_intra, h_i_inter], dim=1))
        h_j_out = self.mlp(torch.cat([h_j_intra, h_j_inter], dim=1))

        return h_i_out, h_j_out


def get_brics_fragments(smiles):
    """
    使用 BRICS 算法分解分子，返回 fragment 的 SMILES 列表。
    """
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return []
    return list(BRICS.BRICSDecompose(mol))

def brics_to_embedding(fragments, embedding_dim=128):
    """
    将 BRICS 片段转换为 one-hot + 哈希嵌入的简易特征（用于测试）。
    实际可替换为预训练子结构编码器。
    """
    embedding = np.zeros(embedding_dim)
    for frag in fragments:
        h = hash(frag) % embedding_dim
        embedding[h] += 1.0
    return embedding / np.linalg.norm(embedding) if np.linalg.norm(embedding) > 0 else embedding

def smiles_to_brics_embedding(smiles, embedding_dim=128):
    """
    综合函数：输入 SMILES，返回 BRICS 特征向量。
    """
    fragments = get_brics_fragments(smiles)
    embedding = brics_to_embedding(fragments, embedding_dim)
    return embedding
