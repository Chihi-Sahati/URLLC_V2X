# URLLC-V2X: Joint Resource Allocation and Computation Offloading in Vehicular Edge Networks
## Transformer-Based Learned Surrogate (TLS) Framework

[![License](https://img.shields.io/badge/License-MIT-emerald.svg)](LICENSE)
[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](requirements.txt)
[![Status](https://img.shields.io/badge/Status-Submitted--to--IEEE-orange.svg)](https://github.com/Chihi-Sahati/URLLC_V2X)
[![Lab](https://img.shields.io/badge/Lab-InnovCOM--Sup'COM-violet.svg)](https://www.supcom.tn)

---

## 📝 Abstract

Ultra-reliable low-latency communications (URLLC) in vehicular edge computing environments demands stringent end-to-end delay guarantees with reliability bounds exceeding conventional Shannon-theoretic limits. This paper addresses the joint optimization of resource block allocation, transmit power control, and computation offloading decisions for vehicular URLLC users under finite blocklength information theory constraints. We consider a comprehensive vehicle-to-everything (V2X) architecture comprising both cellular user equipment (CUE) vehicles communicating with road-side units and vehicle-to-vehicle (V2V) pairs utilizing direct device-to-device links. We formulate a mixed-integer nonlinear programming (MINLP) problem that captures the fundamental trade-offs between spectral efficiency, queue stability, and probabilistic latency guarantees via the Borell-TIS inequality applied to fractional Brownian motion-based jitter models. The queueing analysis employs M/D/1 models with dimensionally consistent service rate definitions incorporating deterministic packet sizes. We prove the NP-hardness of the optimization problem through polynomial-time reduction from the 0-1 Knapsack problem and characterize the sources of non-convexity arising from interference-coupled SINR expressions and non-concave finite blocklength rate functions. A Transformer-based Learned Surrogate (TLS) framework is proposed to approximate optimal resource allocation policies with computational complexity amenable to URLLC latency budgets. Extensive Monte Carlo simulations demonstrate that TLS achieves 94.7% of the optimal solution quality obtained via branch-and-bound while reducing computation time by three orders of magnitude, satisfying the sub-millisecond inference requirement for practical vehicular deployments.

---

## 🚀 Key Features

- **Transformer-Based Learned Surrogate (TLS)**: Approximation of optimal policies with sub-millisecond inference time.
- **Finite Blocklength Analysis**: Optimization under short-packet information theory constraints.
- **Queueing-Aware Resource Allocation**: Integrated M/D/1 models for deterministic packet sizes.
- **Probabilistic Latency Guarantees**: Reliability enforcement via Borell-TIS inequality.
- **Multi-Connectivity V2X**: Unified support for CUE-to-RSU and V2V (D2D) architectures.

---

## 📂 Repository Contents

In accordance with the project guidelines, this repository includes the **abstract** and the **complete implementation code**:

```
URLLC_V2X/
├── code/
│   ├── tls_model/        # Transformer architecture & training
│   ├── optimization/     # MINLP solvers & Baselines (B&B, SCA)
│   ├── simulation/       # V2X channel & queue models
│   └── utils/            # Configurations & Metrics
├── simulations/          # Pre-computed Monte Carlo results
├── requirements.txt      # Dependency list
└── README.md             # This file
```

---

## 🛠️ Usage

### 1. Installation
```bash
git clone https://github.com/Chihi-Sahati/URLLC_V2X.git
cd URLLC_V2X
pip install -r requirements.txt
```

### 2. Execution Example
```python
from code.utils.config import Config
from code.tls_model.transformer_encoder import TLSModel

# Load parameters and pre-trained TLS model
config = Config()
model = TLSModel.load('pretrained/tls_v2.0.pt')

# Execute inference for a given vehicular topology
# ... topology generation logic ...
allocation = model.predict(topology)
```

---

## 📜 License and Citation

This framework is developed as an academic research project at **InnovCOM Lab, Sup'COM Tunisia**, under the supervision of **Dr. Houda Chihi** for submission to the **IEEE Journal**.

### Citation
If you utilize this software in your research, please use the following citation:

```bibtex
@article{alsahati2026urllcv2x,
  title={Transformer-Based Learning for Joint Resource Allocation and Computation Offloading in Vehicular URLLC Edge Networks},
  author={Al-Sahati, AlHussein A. and Chihi, Houda},
  journal={IEEE Journal (Submitted)},
  year={2026},
  publisher={IEEE},
  url={https://github.com/Chihi-Sahati/URLLC_V2X}
}
```

---

## 📧 Contact

- **AlHussein A. Al-Sahati**: [hussein.alagore@gmail.com]
- **Dr. Houda Chihi**: [houda.chihi@supcom.tn]

---
*Version 2.3 - March 2026*
