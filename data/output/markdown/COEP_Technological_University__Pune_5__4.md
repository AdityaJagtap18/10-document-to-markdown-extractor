COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References M. Tech. Dissertation Stage I - End Sem Exam Presentation on

Quantum GNN for Supplier Procurement Risk Analysis

Presented by Aditya Jagtap 712522002

Project Guide Dr. Amit D. Joshi

<!-- image -->

<!-- image -->

Department of Computer Science and Engineering COEP Technological University (COEP Tech), Pune Nov-Dec 2026 司

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Data Sheet

Name:

MIS:

Aditya Jagtap

712522002

Degree:

M.Tech (2025-2027)

Branch:

Computer Engineering

Department: Computer Science and Engineering, COEP Technological University.

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

- 1 Introduction
- 2 Literature Review
- 3 Motivation and Need
- 4 Problem Statement and Objectives
- 5 Proposed Methodology
- 6 Results and Discussion
- 7 Summary
- 8 Concrete Future Plan
- 9 Timeline Chart
- 10 Publication
- 11 References

<!-- image -->

<!-- image -->

### Contents

<!-- image -->

<!-- image -->

###### Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Introduction

- Procurement: sourcing materials from external suppliers so production can continue
- A supply chain is a network; a problem at one node propagates along it
- Risk assessment: predict which suppliers are likely to be disrupted
- Hard: disruptions are rare (class imbalance) and severe events differ from normal history

Figure 1: Supply Chain

<!-- image -->

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

###### Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Introduction Contd...

- GNN: each node aggregates its neighbours into an embedding. GraphSAGE normally samples neighbours for scale; we use the full neighbourhood since our snapshots are small
- For risk: suppliers are nodes, dependencies are edges, output is a risk score per supplier
- Classical limits: over-smoothing and over-squashing
- QGNN: a variational quantum circuit replaces part of the model. Thought to help (hypotheses we test):
- Encoding into a high-dimensional Hilbert space
- Entanglement models feature correlations compactly
- Very few parameters, suited to small data and rare events
- Our design: a small VQC head on a frozen GraphSAGE embedding, as a controlled comparison with classical GraphSAGE - not a quantum-advantage claim

<!-- image -->

<!-- image -->

COEP

Technological

University,

Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

###### Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Literature Review

Table 1: Literature Survey

| Ref   | Author (Year)         | Focus / Method                                                                                                                                                                                                                                                                                      | Limitation                                                                                                                           |
|-------|-----------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| [1]   | Tudisco et al. (2024) | Variational Quantum Circuit (VQC) for fraud classification using PCA-reduced transaction data; demonstrated competitive precision and recall against classical ML models on imbalanced datasets                                                                                                     | Hardware noise reduced model performance                                                                                             |
| [2]   | Faruq et al. (2026)   | Temporal and relational GNNs using timestamp encoding, neighbourhood aggregation, and edge-level link prediction. GraphSAGE vs. XGBoost: ULB - F1 (0.845→0.881), PR-AUC (0.821→0.873); Bank - F1 (0.865→0.896), PR-AUC (0.929→0.953). Proposed GNN achieved PR-AUC of 0.901 (ULB) and 0.966 (Bank). | Demonstrates improvements over classical ML, but its application to supply chain risk management remains to be empirically validated |

<!-- image -->

COEP

Technological

University,

Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

###### Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Literature Survey Contd....

Table 1: Literature Survey (Contd.)

| Ref   | Author (Year)               | Focus / Method                                                                                                                                                                                                                                                                                                           | Limitation                                                                                                                                             |
|-------|-----------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| [3]   | Tian (2026)                 | Comparative evaluation of GCN, GAT, and GraphSAGE using directed transaction graphs and multi-hop neighbourhood aggregation. GraphSAGE achieved F1 = 0.828, AUC-ROC = 0.982, and AP = 0.889, outperforming MLP (F1 = 0.751, AUC-ROC = 0.953, AP = 0.823). Graph topology improved F1 by 9.7% over feature-only learning. | Evidence supporting GNN-based fraud detection and relational risk prediction; applicability to supply chain risk prediction remains to be investigated |
| [4]   | Lamichhane and Rawat (2025) | Survey of Quantum Machine Learning (QML) algorithms, hybrid quantum-classical models, and applications across multiple domains. Reviews QML techniques and their applications.                                                                                                                                           | Identifies limitations related to quantum noise, qubit scalability, and qRAM availability; provides a theoretical foundation for hybrid QGNN research  |

<!-- image -->

COEP

Technological

University,

Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Literature Survey Contd....

###### Table 1: Literature Survey (Contd.)

| Ref   | Author (Year)   | Focus / Method                                                                                                                                                                                          | Limitation                                                                         |
|-------|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------|
| [5]   | Yadav (2021)    | Review of GCN and GAT architectures modelling suppliers as nodes, dependencies as edges, and risk propagation through multi-hop message passing. Captures multi-tier dependencies and risk propagation. | Highlights key GNN challenges and motivates GNN-based supply chain risk prediction |

<!-- image -->

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction Literature Review

###### Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Motivation and Need for Study

- Same structural problem as fraud: rare, high-impact events in a relational network with extreme class imbalance - the setting where QGNN and VQC work has been reported
- Supplier networks are natively graphs: suppliers, hubs and raw-material sources as nodes; dependency and material flow as edges
- Classical GNNs struggle where procurement risk lives: over-smoothing flattens embeddings at depth, over-squashing bottlenecks multi-hop signal
- Gap in the surveyed work:
- Supplier-risk studies are purely classical
- Quantum studies target finance, are surveys, or address inventory
- No QGNN applied to supplier procurement risk
- Need: a controlled comparison against a classical GraphSAGE baseline, so the outcome is defensible either way

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Problem Statement and Objectives

#### Problem statement

Comparative Study of Supplier Procurement Risk Analysis using GNN in Classical and Quantum Computing Environments

To investigate whether a hybrid quantum-classical head, a small variational quantum circuit reading a frozen GraphSAGE supplier embedding, can match or exceed a classical GraphSAGE baseline for supplier disruption-risk prediction, and to identify which architectural and training factors govern its behavior.

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Problem Statement and Objectives

- 1 Study the principles of Graph Neural Networks (GNNs), Quantum Machine Learning (QML), and disruption propagation
- 2 Implement a classical GraphSAGE baseline for supplier disruption-risk prediction and a hybrid QGNN model and compare them
- 3 Implement other GNN models like GAT and GCN
- 4 Evaluate and Optimize Quantum circuit
- 5 Implement same models using NVIDIA cuda-q and real quantum machines

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Proposed Methodology

- 1 Both models share one pipeline up to a single branching point: data generation, preprocessing, graph construction and GraphSAGE encoding are common; only the prediction head differs
- 2 GraphSAGE is trained once to produce 128-dim embeddings, then frozen for a controlled comparison
- 3 Classical head: a two-layer MLP on the frozen embedding
- 4 Quantum head: embeddings projected to 6 dims, RY angle encoded, passed through a 6-qubit, 2-layer Strongly Entangling Circuit (PennyLane, exact backprop, noise-free)
- 5 Both heads share identical training: Adam, early stopping on PR-AUC, fixed 0.5 threshold, evaluated over 30 random seeds

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

###### Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Proposed Methodology Contd....

##### Advantages

- 1 The evaluation goes well beyond a single accuracy number
- 2 The whole data pipeline is leakage-audited and fully reproducible
- 3 The frozen-encoder design makes large-scale comparison actually feasible

##### Disadvantages

- 1 Noise is high across quantum models
- 2 Simulated using pennylane not real hardware
- 3 Everything comes from one synthetic dataset instance

<!-- image -->

<!-- image -->

### Proposed Methodology Contd....

<!-- image -->

Figure 2: System Diagram

<!-- image -->

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Proposed Methodology Contd....

###### Table 2: Technology Stack

| Category                 | Technology / Tool                                                                        |
|--------------------------|------------------------------------------------------------------------------------------|
| Programming language     | Python 3.12                                                                              |
| Deep learning            | PyTorch                                                                                  |
| Graph learning           | PyTorch Geometric (HeteroConv, SAGEConv)                                                 |
| Quantum framework        | PennyLane (default.qubit, ideal noise-free simulator)                                    |
| Graph analysis           | NetworkX (topology validation)                                                           |
| Classical ML diagnostics | scikit-learn                                                                             |
| Dataset                  | Synthetic multi-tier supply-chain graph benchmark: 2,670 nodes, 7,675 edges, 104 periods |
| Hardware                 | CPU only; no physical quantum hardware used                                              |

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Results and Discussion

Table 3: GraphSAGE Classical vs. Quantum GNN

| Metric      | Classical GNN   | QGNN          |
|-------------|-----------------|---------------|
| PR-AUC      | 0.818 ± 0.057   | 0.825 ± 0.129 |
| ROC-AUC     | 0.989           | 0.985         |
| Recall      | 0.973           | 0.820         |
| Brier Score | 0.043           | 0.066         |
| ECE         | 0.049           | 0.341         |

Results obtained using 30 random seeds on the primary temporal split.

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

###### Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Results and Discussion Contd....

Table 4: GraphSAGE PR-AUC Comparison (n=30)

| Configuration                 | PR-AUC        |
|-------------------------------|---------------|
| Classical Full                | 0.818 ± 0.055 |
| Classical Matched             | 0.803 ± 0.063 |
| Angle Encoding (6 qubits)     | 0.825 ± 0.129 |
| Amplitude Encoding (3 qubits) | 0.859 ± 0.078 |

Amplitude encoding achieves the highest mean PR-AUC. Its comparison against matched classical controls is statistically significant after Holm correction (p = 0.0016, Cohen's d = 0.843).

<!-- image -->

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Results and Discussion Contd....

Table 5: QGNN Ablations and Encoding Validation - Primary Split

| Factor         | Configuration                   | Seeds     | PR-AUC        | Outcome                         |
|----------------|---------------------------------|-----------|---------------|---------------------------------|
| Reference      | Classical GraphSAGE-Full        | 30        | 0.818 ± 0.057 | Baseline                        |
| Reference      | QGNN standing reference         | 30        | 0.825 ± 0.129 | Baseline                        |
| Encoding       | Amplitude (3 qubits)            | 30        | 0.860 ± 0.078 | Sig. vs. classical (p = 0.0016) |
| Qubit count    | 4 qubits                        | 5         | 0.847 ± 0.102 | Highest mean/var.               |
| Qubit count    | 8 qubits                        | 5         | 0.810         | Within noise                    |
| Circuit depth  | 1 layer                         | 5         | 0.693         | Worse, dropped                  |
| Circuit depth  | 3 layers                        | 5         | 0.804         | Within noise                    |
| Ansatz         | Hardware-efficient ring         | 5         | 0.807         | Within noise                    |
| Ansatz         | Reduced entanglement            | 5         | 0.814         | Within noise                    |
| Projection     | Nonlinear / pre-norm / PCA      | 2 (pilot) | 0.391-0.729   | Underperformed, dropped         |
| Initialization | Small-Gaussian / identity-like  | 2 (pilot) | 0.726-0.828   | Not confirmed                   |
| Initialization | Identity-like, 5-seed expansion | 5         | 0.777 ± 0.059 | Not reproducible                |
| Encoding       | Scale / clip / re-uploading     | 2 (pilot) | 0.581-0.803   | No improvement                  |

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Results and Discussion Contd....

Figure 3: PR-AUC for all configurations

<!-- image -->

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Literature Review

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

###### Summary

Future Plan

## Summary

- Built a synthetic supply-chain graph
- Trained classical GraphSAGE and hybrid quantum model
- Tested that quantum head properly
- Tested amplitude and angle encoding
- Compared both all the models

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Concrete Future Plan

- Alternative GNN encoders: evaluate GAT and GCN as encoders alongside GraphSAGE, to check whether the hybrid head's behavior is encoder-specific or general
- Alternative quantum encodings: compare amplitude encoding against the current angle encoding, to study its effect on expressivity and trainability of the VQC head
- Circuit evaluation: Evaluating the quantum circuit cost and optimizating them
- Beyond ideal simulation: port the pipeline to CUDA-Q for GPU-accelerated simulation, and run selected configurations on real quantum hardware to assess noise effects

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## Timeline Chart

Figure 4: Timeline Chart

<!-- image -->

<!-- image -->

COEP Technological University, Pune

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### Timeline Chart Contd...

Table 6: Project Timeline (July - December)

| Month      | Planned Work                                                                                                                                                                             |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| July - Aug | Literature review and problem understanding; defining the supplier procurement-risk problem and reviewing recent GNN/QGNN literature                                                     |
| September  | Synthetic supply-chain dataset and heterogeneous graph con- struction; begin classical GraphSAGE baseline                                                                                |
| October    | Complete classical GraphSAGE baseline; design and imple- ment the QGNN - VQC head on the frozen GraphSAGE em- bedding, with training stabilisation (patience, output scaling, LayerNorm) |
| November   | Run experiments comparing classical vs. QGNN on temporal and severity splits; begin analysis and evaluation                                                                              |
| December   | Complete analysis and evaluation (ranking, calibration, stability metrics); write the dissertation report                                                                                |

<!-- image -->

<!-- image -->

## Publication

<!-- image -->

The paper titled "Comparative Analysis of Classical and Quantum based Implementation of GNN" has been communicated on October 13, 2026 at the 5th International Conference on Communication, Electronics and Digital Technologies, organized by the National Institute of Electronics and Information Technology, with publication in the Scopus-indexed Springer Book Series.

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

## References

- [1] S. M. Fareed, "Machine learning-based supplier risk prediction and resilience scoring for strategic sourcing in US manufacturing supply chains," SSRN 6495779, 2026.
- [2] M. Ziaria, A. Soheyli, and A. A. Taleizadeh, "An intelligent analytics framework for supplier selection and delay risk management in sustainable supply chains," Supply Chain Analytics, 2026.
- [3] R. Rahman et al., "Quantum convolutional neural networks: A survey on architectures, applications, and future directions," IEEE Transactions on Neural Networks and Learning Systems, 2026.
- [4] P. Lamichhane and D. B. Rawat, "Quantum machine learning: Recent advances, challenges, and perspectives," IEEE Access, vol. 13, pp. 94057-94105, 2025.
- [5] M. Larbi, Y. Choi, and C. Cheng, "Dual machine learning models for IoT quality and supply chain management," in 2025 Annual Reliability and Maintainability Symposium (RAMS), IEEE, 2025.
- [6] N. Innan, A. Sawaika, A. Dhor, et al., "Financial fraud detection using quantum graph neural networks," Quantum Machine Intelligence, vol. 6, no. 1, 2024. art. 7.
- [7] A. Tudisco, D. Volpe, G. Ranieri, et al., "Evaluating the computational advantages of the variational quantum circuit model in financial fraud detection," IEEE Access, vol. 12, pp. 102918-102940, 2024.
- [8] U. Soni, A. Kumar, S. Bansal, and S. Sharma, "Quantum computing for supply chain management and logistics," in International Conference on Information Science and Communication Technologies - Applications, Trends and Opportunities, IEEE, 2024.
- [9] Jiang, Shen, and Liu, "Quantum inventory model (full title to be added)," 2022. citation details to be completed.
- [10] Yadav, "Survey of gcn/gat risk propagation in supply chains (full title to be added)," 2021. citation details to be completed.
- [11] W. M. Brown et al., "Multi-gpu quantum circuit simulation and the impact of network performance," Computer Physics Communications (2026), 2026.
- [12] M. El Alami et al., "Comparative performance analysis of quantum machine learning architectures for credit card fraud detection," Applied Intelligence, 2026.

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### References ... Contd.

- [13] S. Ganguly, "Hybrid classical-quantum learning for space based data centers: A cuda-q study of variational and photonic backends," Research Square, 2026.
- [14] S. Kim et al., "Image classification and explainability analysis using gpu-based cuda-q hybrid quantum neural networks," IEEE Access 14 (2026), 2026.
- [15] V. Kulkarni et al., "Efficient transpilation of openqasm 3.0 dynamic circuits to cuda-q: Performance and expressiveness advantages," in International Conference on Quantum Communications, Networking, and Computing (QCNC)., IEEE, 2026.
- [16] J. Liu, P. Li, and Y. Wang, "Graph neural networks for modeling complex dependencies in global supply chain networks," Journal of Computing and Electronic Information Management (JCEIM), 2026.
- [17] E. Marevac et al., "Accelerated quantum algorithm prototyping: Modular simulation and noise modelling with cuda support," Journal of Advances in Information Technology 17.6, 2026.
- [18] I. U. Rahman, K. P. Mishu, A. Hassaan, M. T. Ahmed, A. Sarker, and N. K. Papri, "Ai and machine learning driven supply chain and logistics optimization in the us automotive industry," in Proceedings of the 9th International Conference on Inventive Computation Technologies (ICICT), IEEE, 2026.
- [19] E. Yılmaz et al., "Simulating quantum attacks on classical cryptography with cuda-q," in 2026 5th International Informatics and Software Engineering Conference (IISEC)., IEEE, 2026.
- [20] M. Bhutta et al., "Evaluating classical and quantum machine learning for credit card fraud detection: Performance and economic impact," in Cyber Awareness and Research Symposium (CARS)., IEEE, 2025.
- [21] P. Chaudhary et al., "Pattern recognition using qml algorithm for fraud detection in banking," in 2025 International Conference on Networks and Cryptology (NETCRYPT)., IEEE, 2025.
- [22] S. Das et al., "Qfdnn: A resource-efficient variational quantum feature deep neural networks for fraud detection and loan prediction," IEEE Transactions on Computational Social Systems, 2025.
- [23] H. N. H. Gurajada et al., "Quantum computing for fraud detection in real-time payment systems," in 2025 International Conference on Computing Technologies &amp; Data Communication (ICCTDC)., IEEE, 2025.

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### References ... Contd.

- [24] M. R. Hasan, "Building robust ai and machine learning models for supplier risk management: A data-driven strategy for enhancing supply chain resilience in the usa," Advances in Consumer Research, 2025.
- [25] N. Innan et al., "Qfnn-ffd: Quantum federated neural network for financial fraud detection," in 2025 IEEE International Conference on Quantum Software (QSW)., IEEE, 2025.
- [26] S. Majumder et al., "Quanfraud: Quantum state verification scheme for fraud detection in iot-assisted quantum-blockchain networks," IEEE Transactions on Services Computing, 2025.
- [27] E. Mohammadisavadkoohi et al., "A systematic review on quantum machine learning applications in classification," IEEE transactions on artificial intelligence, 2025.
- [28] L. Ren et al., "Quantum support vector machine for fraud detection," in 2025 IEEE 4th International Conference on Computing, Communication, Perception and Quantum Technology (CCPQT)., IEEE, 2025.
- [29] E. Rubinshtein et al., "Performance characterization of quantum simulation in cuda-q," in 2025 IEEE International Conference on Quantum Computing and Engineering (QCE), IEEE, 2025.
- [30] S. Siddiqui et al., "Framework for implementing quantum neural networks in wireless communications," IEEE Access, 2025.
- [31] B. Subbiyan et al., "A quantum-enhanced artificial neural network model for efficient medical image compression," IEEE Access 13, 2025.
- [32] X. Wu, Y. Huang, and W. Bao, "Using gnn to identify supply chain network structure," International Journal of Big Data Intelligent Technology, 2025.
- [33] K. M. Edhrabooh et al., "Ai and ml applications in supply chain management field: A systematic literature review," in 2024 ASU International Conference in Emerging Technologies for Sustainability and Intelligent Systems (ICETSIS), IEEE, 2024.
- [34] C. Huot et al., "Quantum autoencoder for enhanced fraud detection in imbalanced credit card dataset," IEEE Access 12, 2024.

<!-- image -->

MIS No 712522002 - Aditya Jagtap

Introduction

Literature Review

Motivation

Problem Statement and Objectives

Proposed Methodology

Results and Discussion

Summary

Future Plan

Timeline

Publication

References

### References ... Contd.

- [35] S. S. Kamble et al., "Fraud detection using quantum machine learning (qml)," in 2024 Global Conference on Communications and Information Technologies (GCCIT)., IEEE, 2024.
- [36] Y. Kan et al., "Applications of large-scale quantum neural networks based on distributed quantum computing," in 6th International Conference on Wireless Communications and Signal Processing (WCSP). IEEE, IEEE, 2024.
- [37] A. Kukliansky et al., "Network anomaly detection using quantum neural networks on noisy quantum computers," EEE Transactions on Quantum Engineering 5 (2024), 2024.
- [38] A. H. MAHMOOD, "Cybersecurity in the era of quantum computing: Preparing for post-quantum threats," NANOTECHNOLOGY, 2024.
- [39] U. P. Madje et al., "A conceptual model of quantum cryptography techniques used to provide online banking transactions security," in 2024 International Conference on Trends in Quantum Computing and Emerging Business Technologies., IEEE, 2024.
- [40] F. Phillipson, "Quantum computing in logistics and supply chain management an overview," in International Conference on Information Science and Communications Technologies, arXiv, 2024.
- [41] J. K. Sayyad et al., "Optimizing e-commerce supply chains with categorical boosting: A predictive modeling framework," IEEE Access 12 (2024), 2024.
- [42] J. Stein et al., "Cuaoa: A novel cuda-accelerated simulation framework for the qaoa," in IEEE International Conference on Quantum Computing and Engineering, IEEE, 2024.
- [43] T. Vuppala et al., "Hybrid quantum-classical method for bank account fraud detection using quantum encoding and quantum machine learning," in 2024 IEEE MIT Undergraduate Research Technology Conference (URTC)., IEEE, 2024.
- [44] H. Bayraktar et al., "cuquantum sdk: A high-performance library for accelerating quantum science," cuquantum sdk: A high-performance library for accelerating quantum science, 2023.
- [45] J.-S. Kim et al., "Cuda quantum: The platform for integrated quantum-classical computing," in 60th ACM/IEEE Design Automation Conference (DAC)., IEEE, 2023.

<!-- image -->

<!-- image -->

<!-- image -->

<!-- image -->

## Questions/ Discussion

<!-- image -->
