# SoK: Private Transformer Inference Across Systems, Models, and Cryptography

[![Paper](https://img.shields.io/badge/Full_Version-Cryptology_ePrint_2026%2F2005-blue)](https://eprint.iacr.org/2026/2005) [![Reproduction](https://img.shields.io/badge/Artifact-README-orange)](reproduction.md)

Private transformer inference seeks to run models on sensitive inputs while protecting information such as user queries and model parameters. This repository accompanies our paper, **[SoK: Private Transformer Inference Across Systems, Models, and Cryptography](https://eprint.iacr.org/2026/2005)**, and collects research on how to make privacy-preserving transformer inference practical, secure, and scalable.

Whether you are new to the area, comparing protocol designs, or looking for research directions, **start with the curated reading list here**. The repository also retains the [artifact reproduction guide](reproduction.md) from the original README.

## Contents
- [Reading List](#reading-list)
    - [2PC Interactive](#2pc-interactive)
    - [2PC Noninteractive](#2pc-noninteractive)
    - [(2+1)PC](#21pc)
    - [3+PC](#3pc)
- [Contributing](#contributing)
- [Citation](#citation)

## Reading List
To help readers navigate the literature, we organize the papers by security model, making it easier to identify and compare approaches with different security assumptions.

### 2PC Interactive
- THE-X: Privacy-preserving transformer inference with homomorphic encryption [[ACL (Findings) 2022]](https://aclanthology.org/2022.findings-acl.277/)
- MPCViT: Searching for accurate and efficient MPC-friendly vision transformer with heterogeneous attention [[ICCV 2023]](https://ieeexplore.ieee.org/document/10376754) [[Code]](https://github.com/PKU-SEC-Lab/mpcvit)
- Iron: Private inference on transformers [[NeurIPS 2022]](https://proceedings.neurips.cc/paper_files/paper/2022/hash/64e2449d74f84e5b1a5c96ba7b3d308e-Abstract-Conference.html)
- Primer: Fast private transformer inference on encrypted data [[DAC 2023]](https://ieeexplore.ieee.org/document/10247719/)
- LLMs can understand encrypted prompt: Towards privacy-computing friendly transformers [[arXiv 2305.18396]](https://arxiv.org/abs/2305.18396) [[Code]](https://github.com/privateLLM001/Private-LLM-Inference)
- CipherGPT: Secure two-party GPT inference [[TDSC 2026]](https://ieeexplore.ieee.org/document/11408887)
- East: Efficient and accurate secure inference framework for transformer [[TSC 2025]](https://ieeexplore.ieee.org/abstract/document/11027321)
- PriViT: Vision transformers for private inference [[TMLR 2024]](https://openreview.net/forum?id=3CmPvcYJnm)
- BumbleBee: Secure two-party inference framework for large transformers [[NDSS 2025]](https://www.ndss-symposium.org/ndss-paper/bumblebee-secure-two-party-inference-framework-for-large-transformers/) [[Code]](https://github.com/AntCPLab/OpenBumbleBee)
- BOLT: Privacy-preserving, accurate and efficient inference for transformers [[S&P 2024]](https://ieeexplore.ieee.org/document/10646705) [[Code]](https://github.com/cmu-cryptosystems/BOLT)
- CipherFormer: Efficient transformer private inference with low round complexity [[CSCWD 2024]](https://ieeexplore.ieee.org/document/10580655)
- A new PPML paradigm for quantized models [[NDSS 2025]](https://www.ndss-symposium.org/ndss-paper/a-new-ppml-paradigm-for-quantized-models/)
- SecureGPT: A framework for multi-party privacy-preserving transformer inference in GPT [[TIFS 2024]](https://ieeexplore.ieee.org/document/10680647)
- Nimbus: Secure and efficient two-party inference for transformers [[NeurIPS (Poster) 2024]](https://openreview.net/forum?id=G7QS68ICPJ&noteId=2NnVvyoDb4) [[Code]](https://github.com/secretflow/spu/tree/nimbus)
- PrivCirNet: Efficient private inference via block circulant transformation [[NeurIPS (Poster) 2024]](https://openreview.net/forum?id=VPSx3n6ICE) [[Code]](https://github.com/Tianshi-Xu/PrivCirNet)
- Accelerating private large transformers inference through fine-grained collaborative computation [[TIFS 2025]](https://ieeexplore.ieee.org/document/11059953/)
- MPCache: MPC-friendly KV cache eviction for efficient private large language model inference [[NeurIPS (Poster) 2025]](https://openreview.net/forum?id=kd6hcHUl9C) [[Code]](https://github.com/zwxandy/MPCache)
- CipherPrune: Efficient and scalable private transformer inference [[ICLR (Poster) 2025]](https://openreview.net/forum?id=mUMvr33FTu) [[Code]](https://github.com/UCF-Lou-Lab-PET/cipher-prune-inference)
- An efficient private GPT never autoregressively decodes [[ICML (Poster) 2025]](https://openreview.net/forum?id=On7Ffq7Qde)
- Breaking the layer barrier: Remodeling private transformer inference with hybrid CKKS and MPC [[Usenix Security 2025]](https://www.usenix.org/conference/usenixsecurity25/presentation/xu-tianshi) [[Code]](https://github.com/best-orange/blb)
- PrivTF: Efficient and privacy-preserving transformer inference with optimized protocols for secure NLP [[Trans. Netw. Sci. Eng. 2025]](https://ieeexplore.ieee.org/document/11150591/)
- CryptoMoE: Privacy-preserving and scalable mixture of experts inference via balanced expert routing [[NeurIPS (Poster) 2025]](https://openreview.net/forum?id=8pEqukyGrj) [[Code]](https://github.com/PKU-SEC-Lab/CryptoMoE)
- SecMoE: Communication-efficient secure MoE inference via select-then-compute [[AAAI 2026]](https://ojs.aaai.org/index.php/AAAI/article/view/39721)
- PCFormer: Accelerating privacy-preserving transformer inference by partition and combination [[AAAI 2026]](https://ojs.aaai.org/index.php/AAAI/article/view/40033)
- Privacy-friendly adaptation of vision transformers for communication and latency efficient private inference [[WWW 2026]](https://dl.acm.org/doi/10.1145/3774904.3792211)
- SMASH: Scalable maliciously secure hybrid multi-party computation framework for privacy-preserving large language models [[Usenix Security 2026]](https://www.usenix.org/conference/usenixsecurity26/presentation/lv) [[Code]](https://zenodo.org/records/18494350)

### 2PC Noninteractive
- Converting transformers to polynomial form for secure inference over homomorphic encryption [[ICML (Poster) 2024]](https://proceedings.mlr.press/v235/zimerman24a.html)
- Secure transformer inference made non-interactive [[NDSS 2025]](https://www.ndss-symposium.org/ndss-paper/secure-transformer-inference-made-non-interactive/) [[Code]](https://github.com/zju-abclab/NEXUS)
- Transformer-based language models and homomorphic encryption: An intersection with BERT-tiny [[IWSPA@CODASPY 2024]](https://dl.acm.org/doi/10.1145/3643651.3659893) [[Code]](https://github.com/lorenzorovida/FHE-BERT-Tiny)
- Powerformer: Efficient and high-accuracy privacy-preserving language model with homomorphic encryption [[ACL 2025]](https://aclanthology.org/2025.acl-long.543/) [[Code]](https://github.com/thrudgelmir/Powerformer)
- Encryption-friendly LLM architecture [[ICLR (Poster) 2025]](https://openreview.net/forum?id=pbre0HKsfE) [[Code]](https://github.com/Encryption-friendly/Encryption-friendly_LLM_Architecture)
- THOR: Secure transformer inference with homomorphic encryption [[CCS 2025]](https://dl.acm.org/doi/10.1145/3719027.3765150)
- EncryptedLLM: Privacy-preserving large language model inference via GPU-accelerated fully homomorphic encryption [[ICML (Poster) 2025]](https://proceedings.mlr.press/v267/de-castro25a.html) [[Code]](https://github.com/leodec/openfhe-gpu-public)
- MOAI: Module-optimizing architecture for non-interactive secure transformer inference [[ICLR (Poster) 2026]](https://openreview.net/pdf?id=qJn4HtTzhH) [[Code-CPU]](https://github.com/dtc2025ag/MOAI) [[Code-GPU]](https://github.com/dtc2025ag/MOAI_GPU)
- ENSI: Efficient non-interactive secure inference for large language models [[arXiv 2509.09424]](https://arxiv.org/abs/2509.09424)
- Cachemir: Fully homomorphic encrypted inference of generative large language model with KV cache [[arXiv 2602.11470]](https://arxiv.org/abs/2509.09424) [[Code]](https://github.com/sugarhh/ENSI)
- Euston: Efficient and user-friendly secure transformer inference with non-interactivity [[S&P 2026]](https://ieeexplore.ieee.org/document/11573477) [[Code]](https://github.com/FLL-Lab/Euston)

### (2+1)PC
- MPCFormer: Fast, performant and private transformer inference with MPC [[ICLR 2023]](https://openreview.net/forum?id=CWmvjOEhgH-) [[Code]](https://github.com/DachengLi1/MPCFormer)
- RNA-ViT: Reduced-dimension approximate normalized attention vision transformers for latency efficient private inference [[ICCAD 2023]](https://ieeexplore.ieee.org/document/10323702)
- MERGE: Fast private text generation [[AAAI 2024]](https://ojs.aaai.org/index.php/AAAI/article/view/29964) [[Code]](https://github.com/liangzid/MERGE)
- SIGMA: Secure GPT inference with function secret sharing [[PoPETS 2024]](https://petsymposium.org/popets/2024/popets-2024-0107.php) [[Code]](https://github.com/mpc-msri/EzPC/tree/master/GPU-MPC)
- SAL-ViT: Towards latency efficient private inference on ViT using selective attention search with a learnable softmax approximation [[ICCV 2023]](https://ieeexplore.ieee.org/document/10377720/)
- SecFormer: Fast and accurate privacy-preserving inference for transformer models via SMPC [[ACL (Findings) 2024]](https://aclanthology.org/2024.findings-acl.790/) [[Code]](https://github.com/jinglong696/SecFormer)
- PermLLM: Private inference of large language models within 3 seconds under WAN [[arXiv 2405.18744]](https://arxiv.org/abs/2405.18744)
- MPC-minimized secure LLM inference [[arXiv 2408.03561]](https://arxiv.org/abs/2408.03561)
- SHAFT: Secure, handy, accurate, and fast transformer inference [[NDSS 2025]](https://eprint.iacr.org/2025/2324) [[Code]](https://github.com/andeskyl/SHAFT)
- Fission: Distributed privacy-preserving large language model inference [[CNS 2025]](https://ieeexplore.ieee.org/document/11194960)
- SHARK: Actively secure inference using function secret sharing [[S&P 2025]](https://ieeexplore.ieee.org/document/11023349/) [[Code]](https://github.com/kanav99/shark)
- Comet: Accelerating private inference for large language model by predicting activation sparsity [[S&P 2025]](https://ieeexplore.ieee.org/document/11023441)
- CryptPEFT: Efficient and private neural network inference via parameter-efficient fine-tuning [[NDSS 2026]](https://www.ndss-symposium.org/ndss-paper/cryptpeft-efficient-and-private-neural-network-inference-via-parameter-efficient-fine-tuning/) [[Code]](https://github.com/Saisai-Xia/CryptPEFT)
- Secure outlier-aware large language model inference [[ICLR (Poster) 2026]](https://openreview.net/forum?id=Tmrjxq4d7w)
- FuseFSS: Efficient secure LLM inference with function secret sharing [[ICML 2026]](https://openreview.net/forum?id=WpUpj8DrVB)

### 3+PC
- PUMA: Secure inference of LLaMA-7B in five minutes [[Security and Safety 2025]](https://sands.edpsciences.org/articles/sands/full_html/2025/01/sands20250020/sands20250020.html) [[Code]](https://github.com/AntCPLab/puma_benchmarks)
- Privformer: Privacy-preserving transformer with MPC [[EuroS&P 2023]](https://ieeexplore.ieee.org/document/10190506/)
- Ditto: Quantization-aware secure inference of transformers upon MPC [[ICML (Poster), 2024]](https://proceedings.mlr.press/v235/wu24d.html) [[Code]](https://github.com/secretflow/spu/tree/ditto_icml24)
- Privacy-preserving inference for quantized BERT models [[arXiv 2508.01636]](https://arxiv.org/abs/2508.01636)
- Mosformer: Maliciously secure three-party inference framework for large transformers [[CCS 2025]](https://dl.acm.org/doi/10.1145/3719027.3765028) [[Code]](https://github.com/XidianNSS/Mosformer)
- PrivMLLM: Efficient three-party multimodal large language model secure inference supported prompt privacy [[ICNP 2025]](https://ieeexplore.ieee.org/document/11192338)

## Contributing
We welcome suggestions that make this list more useful to the research community:

1. Check [`links.md`](links.md) to avoid duplicate entries.
2. [Open an issue](https://github.com/andeskyl/SoK-PPLLM/issues) to propose a missing paper, broken link, correction, or new relevant resource; alternatively, submit a pull request.
3. For a paper suggestion, please include its **title, authors, year, paper URL**, and, if available, **venue and code/artifact URL**. A short note explaining its relevance to private transformer inference is helpful.

Please prioritize work directly pertinent to **cryptographic private inference of transformers and large language models**. Broader privacy-preserving machine learning references are welcome when they clarify foundational methods or context.

## Citation
If you find our papers helpful for your research, please consider citing them:

[SoK'26](https://eprint.iacr.org/2026/2005)
```bibtex
@inproceedings{uss/KeiC27,
    author    = {Andes Y. L. Kei and Sherman S. M. Chow},
    title     = {{SoK}: {Private} Transformer Inference Across Systems, Models, and Cryptography},
    booktitle = {{USENIX} Security Symposium},
    year      = {2027},
    note      = {To appear},
}
```

[SHAFT](https://eprint.iacr.org/2025/2324)
```bibtex
@inproceedings{ndss/KeiC25,
    author    = {Andes Y. L. Kei and Sherman S. M. Chow},
    title     = {{SHAFT}: {Secure}, Handy, Accurate, and Fast Transformer Inference},
    booktitle = {{NDSS}},
    year      = {2025}
}
```