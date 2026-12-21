# SoK: Private Transformer Inference Across Systems, Models, and Cryptography

[![Paper](https://img.shields.io/badge/Full_Version-Cryptology_ePrint_2026%2F2005-blue)](https://eprint.iacr.org/2026/2005) [![Reproduction](https://img.shields.io/badge/Artifact-Reproduction_Guide-orange)](reproduction.md)

Private transformer inference aims to run transformer models on sensitive inputs while protecting user queries, model parameters, or both. This repository accompanies the paper **"SoK: Private Transformer Inference Across Systems, Models, and Cryptography"**. We examine the literature through three connected levels: systems, models, and cryptography.

Whether you are new to the area, comparing protocol designs, or looking for research directions, **start with the curated reading list here**. The repository also retains the [artifact reproduction guide](reproduction.md) from the original README.

## Contents
- [Reading List](#reading-list)
    - [2PC Interactive](#2pc-interactive)
    - [2PC Noninteractive](#2pc-noninteractive)
    - [(2+1)PC](#21pc)
    - [3+PC](#3pc)
- [Contributing](#contributing)
- [Related Resource and Citation](#related-resource-and-citation)

## Reading List
The papers are organized by **security model**, with the newest publications first within each section. The **Paper** column links to the publication, **Venue** identifies the publication venue or preprint, and **Code** links to resources provided in the original list (a dash means none was listed).

### 2PC Interactive

| Paper | Venue | Code |
| :--- | :--- | :--- |
| [Chameleon: Compute in HE, Re-encode via MPC for private transformer inference](https://arxiv.org/abs/2612.11328) | arXiv 2612.11328 | — |
| **▾ SoK Corpus Freeze: Initial version available by June 30, 2026** | — | — |
| [SMASH: Scalable maliciously secure hybrid multi-party computation framework for privacy-preserving large language models](https://www.usenix.org/conference/usenixsecurity26/presentation/lv) | USENIX Security 2026 | [Code](https://zenodo.org/records/18494350) |
| [CipherGPT: Secure two-party GPT inference](https://ieeexplore.ieee.org/document/11408887) | TDSC 2026 | — |
| [Privacy-friendly adaptation of vision transformers for communication and latency efficient private inference](https://dl.acm.org/doi/10.1145/3774904.3792211) | WWW 2026 | — |
| [PCFormer: Accelerating privacy-preserving transformer inference by partition and combination](https://ojs.aaai.org/index.php/AAAI/article/view/40033) | AAAI 2026 | — |
| [SecMoE: Communication-efficient secure MoE inference via select-then-compute](https://ojs.aaai.org/index.php/AAAI/article/view/39721) | AAAI 2026 | — |
| [CryptoMoE: Privacy-preserving and scalable mixture of experts inference via balanced expert routing](https://openreview.net/forum?id=8pEqukyGrj) | NeurIPS 2025 | [Code](https://github.com/PKU-SEC-Lab/CryptoMoE) |
| [MPCache: MPC-friendly KV cache eviction for efficient private large language model inference](https://openreview.net/forum?id=kd6hcHUl9C) | NeurIPS 2025 | [Code](https://github.com/zwxandy/MPCache) |
| [Accelerating private large transformers inference through fine-grained collaborative computation](https://ieeexplore.ieee.org/document/11059953/) | TIFS 2025 | — |
| [East: Efficient and accurate secure inference framework for transformer](https://ieeexplore.ieee.org/abstract/document/11027321) | TSC 2025 | — |
| [PrivTF: Efficient and privacy-preserving transformer inference with optimized protocols for secure NLP](https://ieeexplore.ieee.org/document/11150591/) | Trans. Netw. Sci. Eng. 2025 | — |
| [Breaking the layer barrier: Remodeling private transformer inference with hybrid CKKS and MPC](https://www.usenix.org/conference/usenixsecurity25/presentation/xu-tianshi) | USENIX Security 2025 | [Code](https://github.com/best-orange/blb) |
| [An efficient private GPT never autoregressively decodes](https://openreview.net/forum?id=On7Ffq7Qde) | ICML 2025 | — |
| [CipherPrune: Efficient and scalable private transformer inference](https://openreview.net/forum?id=mUMvr33FTu) | ICLR 2025 | [Code](https://github.com/UCF-Lou-Lab-PET/cipher-prune-inference) |
| [A new PPML paradigm for quantized models](https://www.ndss-symposium.org/ndss-paper/a-new-ppml-paradigm-for-quantized-models/) | NDSS 2025 | — |
| [BumbleBee: Secure two-party inference framework for large transformers](https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/) | NDSS 2025 | [Code](https://github.com/AntCPLab/OpenBumbleBee) |
| [BOLT: Privacy-preserving, accurate and efficient inference for transformers](https://ieeexplore.ieee.org/document/10646705) | S&P 2024 | [Code](https://github.com/cmu-cryptosystems/BOLT) |
| [CipherFormer: Efficient transformer private inference with low round complexity](https://ieeexplore.ieee.org/document/10580655) | CSCWD 2024 | — |
| [Nimbus: Secure and efficient two-party inference for transformers](https://openreview.net/forum?id=G7QS68ICPJ&noteId=2NnVvyoDb4) | NeurIPS 2024 | [Code](https://github.com/secretflow/spu/tree/nimbus) |
| [PrivCirNet: Efficient private inference via block circulant transformation](https://openreview.net/forum?id=VPSx3n6ICE) | NeurIPS 2024 | [Code](https://github.com/Tianshi-Xu/PrivCirNet) |
| [PriViT: Vision transformers for private inference](https://openreview.net/forum?id=3CmPvcYJnm) | TMLR 2024 | — |
| [SecureGPT: A framework for multi-party privacy-preserving transformer inference in GPT](https://ieeexplore.ieee.org/document/10680647) | TIFS 2024 | — |
| [LLMs can understand encrypted prompt: Towards privacy-computing friendly transformers](https://arxiv.org/abs/2305.18396) | arXiv 2305.18396 | [Code](https://github.com/privateLLM001/Private-LLM-Inference) |
| [MPCViT: Searching for accurate and efficient MPC-friendly vision transformer with heterogeneous attention](https://ieeexplore.ieee.org/document/10376754) | ICCV 2023 | [Code](https://github.com/PKU-SEC-Lab/mpcvit) |
| [Primer: Fast private transformer inference on encrypted data](https://ieeexplore.ieee.org/document/10247719/) | DAC 2023 | — |
| [Iron: Private inference on transformers](https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html) | NeurIPS 2022 | — |
| [THE-X: Privacy-preserving transformer inference with homomorphic encryption](https://aclanthology.org/2022.findings-acl.277/) | ACL Findings 2022 | — |

[Back to contents](#contents)

### 2PC Noninteractive

| Paper | Venue | Code |
| :--- | :--- | :--- |
| [ROSETTA: Efficient and accurate privacy-preserving LLM decoding via hybrid CKKS/TFHE evaluation](https://dl.acm.org/doi/10.1145/3830454.3846549) | CCS 2026 | — |
| **▾ SoK Corpus Freeze: Initial version available by June 30, 2026** | — | — |
| [Tricycle: Private transformer inference with tricyclic encodings](https://dl.acm.org/doi/10.1145/3830454.3846818) | CCS 2026 | — |
| [Cachemir: Fully homomorphic encrypted inference of generative large language model with KV cache](https://arxiv.org/abs/2602.11470) | arXiv 2602.11470 | — |
| [Euston: Efficient and user-friendly secure transformer inference with non-interactivity](https://ieeexplore.ieee.org/document/11573477) | S&P 2026 | [Code](https://github.com/FLL-Lab/Euston) |
| [MOAI: Module-optimizing architecture for non-interactive secure transformer inference](https://openreview.net/pdf?id=qJn4HtTzhH) | ICLR 2026 | [Code (CPU)](https://github.com/dtc2025ag/MOAI) · [Code (GPU)](https://github.com/dtc2025ag/MOAI_GPU) |
| [THOR: Secure transformer inference with homomorphic encryption](https://dl.acm.org/doi/10.1145/3719027.3765150) | CCS 2025 | — |
| [Powerformer: Efficient and high-accuracy privacy-preserving language model with homomorphic encryption](https://aclanthology.org/2025.acl-long.543/) | ACL 2025 | [Code](https://github.com/thrudgelmir/Powerformer) |
| [EncryptedLLM: Privacy-preserving large language model inference via GPU-accelerated fully homomorphic encryption](https://proceedings.mlr.press/v267/de-castro25a.html) | ICML 2025 | [Code](https://github.com/leodec/openfhe-gpu-public) |
| [Encryption-friendly LLM architecture](https://openreview.net/forum?id=pbre0HKsfE) | ICLR 2025 | [Code](https://github.com/Encryption-friendly/Encryption-friendly_LLM_Architecture) |
| [ENSI: Efficient non-interactive secure inference for large language models](https://arxiv.org/abs/2509.09424) | arXiv 2509.09424 | — |
| [Secure transformer inference made non-interactive](https://www.ndss-symposium.org/ndss-paper/secure-transformer-inference-made-non-interactive/) | NDSS 2025 | [Code](https://github.com/zju-abclab/NEXUS) |
| [Converting transformers to polynomial form for secure inference over homomorphic encryption](https://proceedings.mlr.press/v235/zimerman24a.html) | ICML 2024 | — |
| [Transformer-based language models and homomorphic encryption: An intersection with BERT-tiny](https://dl.acm.org/doi/10.1145/3643651.3659893) | IWSPA@CODASPY 2024 | [Code](https://github.com/lorenzorovida/FHE-BERT-Tiny) |

[Back to contents](#contents)

### (2+1)PC

| Paper | Venue | Code |
| :--- | :--- | :--- |
| [FuseFSS: Efficient secure LLM inference with function secret sharing](https://openreview.net/forum?id=WpUpj8DrVB) | ICML 2026 | — |
| [SPRINT: Scalable secure & differentially private inference for transformers](https://petsymposium.org/popets/2026/popets-2026-0008.php) | PoPETs 2026 | [Code](https://github.com/SAP/sprint) |
| [Secure outlier-aware large language model inference](https://openreview.net/forum?id=Tmrjxq4d7w) | ICLR 2026 | — |
| [CryptPEFT: Efficient and private neural network inference via parameter-efficient fine-tuning](https://www.ndss-symposium.org/ndss-paper/cryptpeft-efficient-and-private-neural-network-inference-via-parameter-efficient-fine-tuning/) | NDSS 2026 | [Code](https://github.com/Saisai-Xia/CryptPEFT) |
| [Fission: Distributed privacy-preserving large language model inference](https://ieeexplore.ieee.org/document/11194960) | CNS 2025 | — |
| [Comet: Accelerating private inference for large language model by predicting activation sparsity](https://ieeexplore.ieee.org/document/11023441) | S&P 2025 | — |
| [SHARK: Actively secure inference using function secret sharing](https://ieeexplore.ieee.org/document/11023349/) | S&P 2025 | [Code](https://github.com/kanav99/shark) |
| [SHAFT: Secure, handy, accurate, and fast transformer inference](https://eprint.iacr.org/2025/2324) | NDSS 2025 | [Code](https://github.com/andeskyl/SHAFT) |
| [MERGE: Fast private text generation](https://ojs.aaai.org/index.php/AAAI/article/view/29964) | AAAI 2024 | [Code](https://github.com/liangzid/MERGE) |
| [MPC-minimized secure LLM inference](https://arxiv.org/abs/2408.03561) | arXiv 2408.03561 | — |
| [PermLLM: Private inference of large language models within 3 seconds under WAN](https://arxiv.org/abs/2405.18744) | arXiv 2405.18744 | — |
| [SecFormer: Fast and accurate privacy-preserving inference for transformer models via SMPC](https://aclanthology.org/2024.findings-acl.790/) | ACL Findings 2024 | [Code](https://github.com/jinglong696/SecFormer) |
| [SIGMA: Secure GPT inference with function secret sharing](https://petsymposium.org/popets/2024/popets-2024-0107.php) | PoPETS 2024 | [Code](https://github.com/mpc-msri/EzPC/tree/master/GPU-MPC) |
| [MPCFormer: Fast, performant and private transformer inference with MPC](https://openreview.net/forum?id=CWmvjOEhgH-) | ICLR 2023 | [Code](https://github.com/DachengLi1/MPCFormer) |
| [RNA-ViT: Reduced-dimension approximate normalized attention vision transformers for latency efficient private inference](https://ieeexplore.ieee.org/document/10323702) | ICCAD 2023 | — |
| [SAL-ViT: Towards latency efficient private inference on ViT using selective attention search with a learnable softmax approximation](https://ieeexplore.ieee.org/document/10377720/) | ICCV 2023 | — |

[Back to contents](#contents)

### 3+PC

| Paper | Venue | Code |
| :--- | :--- | :--- |
| [Efficient three-party function secret sharing for secure transformer inference](https://arxiv.org/abs/2612.16294) | arXiv 2612.16294 | [Code](https://github.com/FLL-jyz/3PC-FSS-for-STI) |
| **▾ SoK Corpus Freeze: Initial version available by June 30, 2026** | — | — |
| [Mosformer: Maliciously secure three-party inference framework for large transformers](https://dl.acm.org/doi/10.1145/3719027.3765028) | CCS 2025 | [Code](https://github.com/XidianNSS/Mosformer) |
| [Privacy-preserving inference for quantized BERT models](https://arxiv.org/abs/2508.01636) | arXiv 2508.01636 | — |
| [PrivMLLM: Efficient three-party multimodal large language model secure inference supported prompt privacy](https://ieeexplore.ieee.org/document/11192338) | ICNP 2025 | — |
| [PUMA: Secure inference of LLaMA-7B in five minutes](https://sands.edpsciences.org/articles/sands/full_html/2025/01/sands20250020/sands20250020.html) | Security and Safety 2025 | [Code](https://github.com/AntCPLab/puma_benchmarks) |
| [Ditto: Quantization-aware secure inference of transformers upon MPC](https://proceedings.mlr.press/v235/wu24d.html) | ICML 2024 | [Code](https://github.com/secretflow/spu/tree/ditto_icml24) |
| [Privformer: Privacy-preserving transformer with MPC](https://ieeexplore.ieee.org/document/10190506/) | EuroS&P 2023 | — |

[Back to contents](#contents)

## Contributing
We welcome suggestions that make this list more useful to the research community:

1. [Open an issue](https://github.com/andeskyl/SoK-PPLLM/issues) to propose a missing paper, broken link, correction, or new relevant resource; alternatively, submit a pull request.
2. For a paper suggestion, please include its **title, authors, year, paper URL**, and, if available, **venue and code/artifact URL**. A short note explaining its relevance to private transformer inference is helpful.

Please prioritize work directly pertinent to **cryptographic private inference of transformers and large language models**. Broader privacy-preserving machine learning references are welcome when they clarify foundational methods or context.

[Back to contents](#contents)

## Related Resource and Citation

If you find this repository or our work useful, we would appreciate a citation to the relevant paper(s).

### SoK: Private Transformer Inference Across Systems, Models, and Cryptography

**[Paper](https://eprint.iacr.org/2026/2005)**

Our SoK examines private transformer inference across **systems, models, and cryptography**, highlighting security considerations, cross-layer trade-offs, and open research directions.

```bibtex
@inproceedings{uss/KeiC27,
    author    = {Andes Y. L. Kei and Sherman S. M. Chow},
    title     = {{SoK}: {Private} Transformer Inference Across Systems, Models, and Cryptography},
    booktitle = {{USENIX} Security Symposium},
    year      = {2027},
    note      = {To appear}
}
```

### SHAFT: Secure, Handy, Accurate, and Fast Transformer Inference

**[Paper](https://eprint.iacr.org/2025/2324) | [Code](https://github.com/andeskyl/SHAFT)**

Published at **NDSS 2025** and honored with the **Distinguished Artifact Award**, SHAFT is our privacy-preserving transformer inference framework. It introduces efficient protocols for key nonlinear operations, including **softmax and GELU**, while emphasizing accuracy, efficiency, and ease of deployment.

```bibtex
@inproceedings{ndss/KeiC25,
    author    = {Andes Y. L. Kei and Sherman S. M. Chow},
    title     = {{SHAFT}: {Secure}, Handy, Accurate, and Fast Transformer Inference},
    booktitle = {{NDSS}},
    year      = {2025}
}
```
[Back to contents](#contents)