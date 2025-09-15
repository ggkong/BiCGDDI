Of course. Here is the English version of the `README.md` file, translated from the Chinese version you provided.

-----

# BiCGDDI: Dual-View Learning of SMILES Sequences and Molecular Graphs for Multi-Class Pharmacodynamic DDI Prediction

[](https://opensource.org/licenses/MIT)
[](https://www.python.org/downloads/release/python-380/)


**BiCGDDI** is an innovative deep learning framework designed to accurately predict pharmacodynamic drug-drug interactions (PD-DDIs). Unlike traditional binary models that only determine if an interaction exists, BiCGDDI classifies PD-DDIs into three distinct categories: **"additive"**, **"antagonistic"**, and **"Others"**. This provides more fine-grained guidance for drug development and clinical practice.

This repository contains the official implementation for the paper **"BiCGDDI: Dual-View Learning of SMILES Sequences and Molecular Graphs for Multi-Class Pharmacodynamic Drug–Drug Interaction Prediction"**.

## 📖 Introduction

Drug-drug interactions (DDIs) represent a critical challenge in clinical pharmacology. Pharmacodynamic DDIs (PD-DDIs), in particular, directly impact the therapeutic effects and potential adverse reactions of drugs. However, most existing computational methods overlook the specific types of these interactions.

To address this gap, we propose **BiCGDDI**. The model innovatively treats a drug's **SMILES sequence** as a 1D signal and its **molecular structure** as a graph signal, extracting and fusing features from both perspectives through a dual-view learning framework:

1.  **Sequence View**: A Convolutional Neural Network (CNN) captures n-gram patterns at the **functional group** level from SMILES strings, which are often decisive in pharmacodynamic mechanisms.
2.  **Graph View**: A Graph Attention Network (GAT) learns topological information at the **atomic and substructure** level from molecular graphs.

By fusing these complementary features, BiCGDDI generates a more comprehensive and nuanced drug representation, significantly improving the prediction accuracy for different PD-DDI types.

## ✨ Key Features

  * **First Multi-Class PD-DDI Prediction Model**: For the first time, this work frames PD-DDI prediction from SMILES data as a three-class classification task (additive, antagonistic, others), better aligning with pharmacological theory and clinical needs.
  * **High-Quality Benchmark Dataset**: We constructed the first SMILES-oriented pharmacodynamic interaction dataset from the MecDDI database, resolving data redundancy and conflicts to provide a standardized benchmark for future research.
  * **Innovative Dual-View Fusion Framework**: The model combines the chemical syntax information from SMILES sequences with the topological structure from molecular graphs, achieving a multi-dimensional, in-depth representation of drug features.
  * **Focus on New Drug Prediction**: Our experimental design covers three realistic scenarios ("Old-Old", "New-Old", and "New-New" drugs), demonstrating the model's strong generalization capabilities for predicting interactions involving novel drugs.

## 🏗️ Model Architecture

The overall architecture of BiCGDDI is shown below (consistent with Figure 1 in the paper):

*(Please replace this link with the actual image path in your repository)*

The model consists of three main components:

1.  **Sequence Feature Extraction Module**:
      - **Input**: Drug SMILES string.
      - **Method**: A character-level CNN with multi-scale 1D convolutional kernels to capture local chemical patterns (e.g., functional groups).
      - **Output**: A sequence feature vector, $h\_{seq}$.
2.  **Graph Feature Extraction Module**:
      - **Input**: Molecular graph converted from SMILES.
      - **Method**: A two-layer, multi-head Graph Attention Network (GAT) that aggregates neighbor node information to learn atomic and substructure representations.
      - **Output**: A graph feature vector, $h\_{graph}$.
3.  **Feature Fusion and Prediction Module**:
      - **Method**: The sequence and graph feature vectors for a drug pair (A, B) are concatenated `[h_A; h_B]` and fed into a Multi-Layer Perceptron (MLP) classifier.
      - **Output**: A probability distribution over the three interaction classes.

## 📊 Experimental Results

We conducted a comprehensive evaluation of our model under three validation settings (Old-Old, New-Old, and New-New). The results show that BiCGDDI significantly outperforms baseline models across all metrics, especially Accuracy and F1-score.

**Performance Comparison in the New-New Setting:**

| Model         | ACC ($\\uparrow$) | Additive (F1) | Antagonistic (F1) | Others (F1) |
|---------------|:----------------:|:-------------:|:-----------------:|:-----------:|
| SVM           | 0.6918           | 0.7734        | 0.4035            | 0.6374      |
| Transformer   | 0.6446           | 0.7205        | 0.2906            | 0.5695      |
| MSDAFL        | 0.6798           | 0.7543        | 0.4190            | 0.5988      |
| **BiCGDDI (Ours)** | **0.7272** | **0.7848** | 0.4060            | **0.6939** |

For more detailed results, please refer to our paper.

## 🚀 Getting Started

### 1\. Environment Setup

We recommend using Conda to create an isolated Python environment.

```bash
# Clone this repository
git clone https://github.com/your-username/BiCGDDI.git
cd BiCGDDI

# Create and activate the Conda environment
conda create -n bicgddi python=3.8
conda activate bicgddi

# Install dependencies (requires PyTorch, RDKit, etc.)
# It is recommended to install PyTorch first
# e.g., conda install pytorch torchvision torchaudio cudatoolkit=11.3 -c pytorch
pip install -r requirements.txt
```

### 2\. Data Preparation

Please download our processed dataset from [Link] and unzip it into the `data/` directory. The directory structure should be as follows:

```
BiCGDDI/
├── data/
│   ├── train.csv
│   ├── val.csv
│   ├── test_old_old.csv
│   ├── test_new_old.csv
│   └── test_new_new.csv
├── src/
│   ├── model.py
│   └── ...
├── train.py
└── predict.py
```

### 3\. Model Training

You can train the model using the following command. Use the `--setting` argument to switch between different validation scenarios.

```bash
# Train the model (e.g., for the New-Old setting)
python train.py \
    --data_path ./data/ \
    --setting 'New-Old' \
    --epochs 100 \
    --batch_size 64 \
    --lr 0.001
```

The trained model weights will be saved in the `checkpoints/` directory.

### 4\. Prediction / Inference

We provide a script to predict the interaction type for any two drug SMILES strings.

```bash
python predict.py \
    --model_path ./checkpoints/best_model.pth \
    --smiles1 "CC1=C(C=C(C=C1)NC(=O)C2=CC=C(C=C2)CN3CCN(CC3)C)NC4=NC=CC(=N4)C5=CN=CC=C5" \
    --smiles2 "CC(C)(C)OC(=O)N1CCC(CC1)N2C3=CC=CC=C3NC4=C2C=C(C=C4)Cl"
```

The prediction result will be printed to the console.

## 📜 Citation

If you use BiCGDDI or our dataset in your research, please cite our paper:

```bibtex
@inproceedings{wang2026bicgddi,
  title={{BiCGDDI: Dual-View Learning of SMILES Sequences and Molecular Graphs for Multi-Class Pharmacodynamic Drug–Drug Interaction Prediction}},
  author={Wang, Jianing and Kong, Ge and Lei, Xinyue and Wang, Juan},
  booktitle={2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)},
  year={2026},
  organization={IEEE}
}
```

## 🙏 Acknowledgments

This work was supported by:

  * The Natural Science Foundation of Inner Mongolia Province (Grant No. 2024JQ17)
  * The 2024 Youth Science and Technology Talent Development Project (Youth Science and Technology Talents) of the Education Department of Inner Mongolia Autonomous Region of China (Grant No. NJYT24036)
  * The Key R\&D and Achievement Transformation (Grant No. 2025YFHH0053) of the Department of Science and Technology of Inner Mongolia Autonomous Region.

We gratefully acknowledge their support.

## 📄 License

This project is licensed under the [MIT License](https://www.google.com/search?q=LICENSE).
