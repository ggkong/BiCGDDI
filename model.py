import torch
import torch.nn as nn
import torch.nn.functional as F
from torch_geometric.nn import GATConv, global_mean_pool

class GNNEncoder(nn.Module):
    """基于 GAT（Graph Attention Network）的 GNN 处理分子结构"""
    def __init__(self, in_dim, hidden_dim):
        super(GNNEncoder, self).__init__()
        self.gnn1 = GATConv(in_dim, hidden_dim, heads=4, concat=True)  # GAT 图注意力层
        self.gnn2 = GATConv(hidden_dim * 4, hidden_dim, heads=4, concat=False)  # 降维

    def forward(self, x, edge_index, batch):
        x = F.relu(self.gnn1(x, edge_index))
        x = F.relu(self.gnn2(x, edge_index))
        x = global_mean_pool(x, batch)  # 图池化，生成图级别表征
        return x  # 输出 (batch_size, hidden_dim)

class TransformerEncoder(nn.Module):
    """基于 Transformer 的药物特征提取"""
    def __init__(self, input_dim, hidden_dim, num_heads=4, num_layers=2):
        super(TransformerEncoder, self).__init__()
        self.encoder_layer = nn.TransformerEncoderLayer(d_model=hidden_dim, nhead=num_heads)
        self.transformer = nn.TransformerEncoder(self.encoder_layer, num_layers=num_layers)
        self.fc = nn.Linear(input_dim, hidden_dim)

    def forward(self, x):
        x = self.fc(x)  # 线性变换到 hidden_dim 维度
        x = x.unsqueeze(1)  # 添加 sequence 维度
        x = self.transformer(x)
        return x.squeeze(1)  # (batch_size, hidden_dim)

class CrossAttention(nn.Module):
    """交叉注意力机制，捕捉药物相互作用"""
    def __init__(self, hidden_dim):
        super(CrossAttention, self).__init__()
        self.query = nn.Linear(hidden_dim, hidden_dim)
        self.key = nn.Linear(hidden_dim, hidden_dim)
        self.value = nn.Linear(hidden_dim, hidden_dim)
        self.softmax = nn.Softmax(dim=-1)

    def forward(self, drug1, drug2):
        Q = self.query(drug1)
        K = self.key(drug2)
        V = self.value(drug2)
        attn = self.softmax(torch.bmm(Q.unsqueeze(1), K.unsqueeze(2)).squeeze(2))  # 计算注意力
        output = attn * V  # 交叉注意力加权
        return output

class DDI_Predictor(nn.Module):
    """DDI 预测模型：GNN + Transformer + Cross-Attention + MLP"""
    def __init__(self, gnn_input_dim=64, feature_dim=1024, hidden_dim=256, num_classes=1):
        super(DDI_Predictor, self).__init__()
        self.gnn = GNNEncoder(gnn_input_dim, hidden_dim)  # GNN 模块
        self.transformer = TransformerEncoder(feature_dim, hidden_dim)  # Transformer 模块
        self.cross_attn = CrossAttention(hidden_dim)  # 交叉注意力
        self.classifier = nn.Sequential(
            nn.Linear(hidden_dim * 3, 128),
            nn.ReLU(),
            nn.Linear(128, num_classes),
            nn.Sigmoid()  # 适用于二分类任务
        )

    def forward(self, drug1_gnn, drug2_gnn, edge_index1, edge_index2, batch1, batch2, drug1_feat, drug2_feat):
        # GNN 提取分子结构特征
        drug1_gnn_embed = self.gnn(drug1_gnn, edge_index1, batch1)  # (batch_size, hidden_dim)
        drug2_gnn_embed = self.gnn(drug2_gnn, edge_index2, batch2)

        # Transformer 提取药物高维特征
        drug1_trans_feat = self.transformer(drug1_feat)  # (batch_size, hidden_dim)
        drug2_trans_feat = self.transformer(drug2_feat)

        # 交叉注意力机制
        interaction = self.cross_attn(drug1_trans_feat, drug2_trans_feat)  # (batch_size, hidden_dim)

        # 拼接所有信息
        combined = torch.cat([drug1_gnn_embed, drug2_gnn_embed, interaction], dim=1)

        # 分类
        output = self.classifier(combined)  # (batch_size, num_classes)
        return output
