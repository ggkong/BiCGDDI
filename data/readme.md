## 文件作用
Drug_Drug_Interaction_Pair.csv 仅仅包含ID 和 Name 

A_Drug_ID,A_Drug_Name,B_Drug_ID,B_Drug_Name

Drug_General_information.csv 

| 字段名                  | 含义说明                                                                 |
|----------------------|--------------------------------------------------------------------------|
| Drug_ID              | 药物的唯一标识符，用于数据库索引（如 D12345）                                |
| Drug_Name            | 药物的标准名称（如 Paracetamol、Ibuprofen）                                 |
| PubChem_CID          | PubChem 化学数据库中的唯一编号（Compound ID）                              |
| Synonymous           | 药物的别名、商品名或其他常用名称（如 Tylenol 是 Paracetamol 的商品名）         |
| Therapeutic_Class    | 药物的治疗类别（如 抗生素、镇痛药、抗肿瘤药等）                               |
| Drug_Type            | 药物类型（如 小分子药物、抗体、疫苗等）                                      |
| InChI                | 国际化学标识符（International Chemical Identifier），表示化学结构的标准字符串     |
| InChIKey             | InChI 的哈希值形式，固定长度，便于检索                                        |
| **Canonical_SMILES** | 标准 SMILES 表达式，用于表示化学结构的简化分子线性输入系统                    |
| CAS_Number           | 化学文摘社登记号（Chemical Abstracts Service Number），化合物的唯一编号         |
| Formula              | 分子式，如 C8H9NO2，表示药物的原子组成                                       |
| ChEBI                | ChEBI 数据库中的标识符（Chemical Entities of Biological Interest）           |
| Disease_Class        | 药物治疗的疾病类别（如 心血管疾病、糖尿病、癌症等）                           |

Pharmacodynamic_additive_effects.csv 促进作用的csv


191,808 DDI tuples with 1706 drugs,