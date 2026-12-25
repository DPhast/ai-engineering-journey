# Lộ trình cột mốc từng ngày (3 giờ/ngày · Không ngày nghỉ)

- **Bắt đầu:** Ngày 01 — `2026-12-21` (T2)
- **Hoàn thành (kèm 2 Capstone):** Ngày 132 — `2027-05-01` (T7)
- **Tổng thời lượng ước tính:** **356.8 giờ** trên **132 ngày liên tục** (21 giờ/tuần, trung bình ~162 phút/ngày)
- **Cách tính "hoàn thành 1 ngày":** Đọc hiểu ý chính → Tự gõ phần code cốt lõi vào `my-practice/` → Chạy đối chiếu code gốc → Làm quiz / thử sửa tham số → Tích `[x]` ngày đó và ghi 1 dòng vào `Progress log` trong [LEARNING.md](./LEARNING.md).
- **Lưu ý phần dư:** Ngày nào tổng thời lượng bài < 180 phút thì dùng phần thời gian còn lại để tự gõ lại code, làm bài trong `ai-engineering-from-scratch/practice/` hoặc ôn lại bài cũ. Ngày nào nhỉnh hơn 180 phút (tối đa 195 phút) thì vẫn giữ trọn bài để không cắt dở.

> Nguồn bài học & thời lượng ước tính lấy trực tiếp từ [`ai-engineering-from-scratch/ROADMAP.md`](./ai-engineering-from-scratch/ROADMAP.md) và [`my-practice/00-python-basics/README.md`](./my-practice/00-python-basics/README.md).

## Tổng quan các chặng & ngày cán đích

| Chặng | Ngày | Từ → Đến | Số ngày | Giờ ước tính |
|---|---|---|---|---|
| Giai đoạn 0 · Python vỡ lòng | 001–007 | `2026-12-21` → `2026-12-27` | 7 | 21.0h |
| Giai đoạn 0 · Phase 0 (Setup & Tooling) | 008–011 | `2026-12-28` → `2026-12-31` | 4 | 10.2h |
| Giai đoạn 1 · Phase 1 (Math Foundations) | 012–017 | `2027-01-01` → `2027-01-06` | 6 | 15.2h |
| Giai đoạn 1 · Phase 2 (ML Fundamentals) | 018–025 | `2027-01-07` → `2027-01-14` | 8 | 20.2h |
| Giai đoạn 1 · Phase 3 (Deep Learning Core) | 026–030 | `2027-01-15` → `2027-01-19` | 5 | 14.5h |
| Giai đoạn 2 · Phase 5 (NLP — Lõi) | 031–035 | `2027-01-20` → `2027-01-24` | 5 | 14.8h |
| Giai đoạn 2 · Phase 7 (Transformers Deep Dive) | 036–041 | `2027-01-25` → `2027-01-30` | 6 | 16.2h |
| Giai đoạn 2 · Phase 9 (RL — Đệm cho RLHF) | 042–043 | `2027-01-31` → `2027-02-01` | 2 | 5.2h |
| Giai đoạn 2 · Phase 10 (LLMs from Scratch) | 044–050 | `2027-02-02` → `2027-02-08` | 7 | 20.0h |
| Giai đoạn 3 · Phase 11 (LLM Engineering) | 051–057 | `2027-02-09` → `2027-02-15` | 7 | 18.8h |
| Giai đoạn 3 · Phase 13 (Tools, MCP & Agent Skills) | 058–075 | `2027-02-16` → `2027-03-05` | 18 | 43.2h |
| Giai đoạn 3 · Phase 14 (Agent Engineering) | 076–096 | `2027-03-06` → `2027-03-26` | 21 | 56.4h |
| Giai đoạn 4 · Phase 15 (Autonomous — Chọn lọc) | 097–099 | `2027-03-27` → `2027-03-29` | 3 | 6.5h |
| Giai đoạn 4 · Phase 16 (Multi-Agent — Chọn lọc) | 100–102 | `2027-03-30` → `2027-04-01` | 3 | 8.0h |
| Giai đoạn 4 · Docker & Linux (từ Phase 0) | 103–103 | `2027-04-02` → `2027-04-02` | 1 | 2.0h |
| Giai đoạn 4 · Phase 17 (Infra & Prod — Chọn lọc) | 104–107 | `2027-04-03` → `2027-04-06` | 4 | 10.8h |
| Giai đoạn 4 · Phase 18 (Safety & Alignment — Chọn lọc) | 108–110 | `2027-04-07` → `2027-04-09` | 3 | 7.8h |
| Giai đoạn 4 · Capstone 1 (RAG over Codebase) | 111–120 | `2027-04-10` → `2027-04-19` | 10 | 30.0h |
| Giai đoạn 4 · Capstone 2 (Terminal Coding Agent) | 121–132 | `2027-04-20` → `2027-05-01` | 12 | 36.0h |

## Giai đoạn 0 · Python vỡ lòng *(Ngày 001–007 · 21.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [x] | 001 | `2026-12-21` (T2) | **PY-01** Biến, kiểu dữ liệu, phép toán, f-string & neuron tuyến tính *(Chạy + sửa `day01_hello_ai.py`, tự viết bài tính điểm TB & 5 bài phép toán nhỏ)* | 180p |
| [x] | 002 | `2026-12-22` (T3) | **PY-02** Điều kiện `if/elif/else` & vòng lặp `for/while` *(Tự viết `day02_loops.py`: mô phỏng giảm `loss`, đếm số chia hết 3/5, bảng cửu chương)* | 180p |
| [x] | 003 | `2026-12-23` (T4) | **PY-03** Hàm (`def`), tham số mặc định, `return` & type hints *(Tự viết `day03_functions.py`: `normalize()`, `predict_linear()`, tách hàm nhỏ)* | 180p |
| [x] | 004 | `2026-12-24` (T5) | **PY-04** `list`, `tuple`, `dict`, `set` & list comprehension *(Tự viết `day04_collections.py`: dot product với `zip()`, đếm từ Bag-of-Words)* | 180p |
| [x] | 005 | `2026-12-25` (T6) | **PY-05** Đọc/ghi file text, CSV, JSON & `try/except` *(Tự viết `day05_files_json.py`: lưu/đọc `config.json`, đọc CSV tính điểm an toàn)* | 180p |
| [ ] | 006 | `2026-12-26` (T7) | **PY-06** `class`, `@dataclass` & tổ chức module *(Tự viết `day06_classes.py`: `@dataclass Sample`, `CounterModel` (`fit`/`predict`))* | 180p |
| [ ] | 007 | `2026-12-27` (CN) | **PY-07** Tổng hợp Tuần 1 & nhập môn NumPy *(Tự viết `day07_numpy_intro.py`: benchmark dot product 100k phần tử & z-score normalize)* | 180p |

## Giai đoạn 0 · Phase 0 (Setup & Tooling) *(Ngày 008–011 · 10.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 008 | `2026-12-28` (T2) | **P00-L01** Dev Environment *(Ôn nhanh (đã pass `verify.py --route beginner`))*<br>**P00-L10** Terminal & Shell<br>**P00-L02** Git & Collaboration<br>**P00-L06** Python Environments | 195p |
| [ ] | 009 | `2026-12-29` (T3) | **P00-L05** Jupyter Notebooks<br>**P00-L13** Python for AI Engineering *(Bài trọng tâm nhất Phase 0 — gõ lại toàn bộ ví dụ + NumPy)* | 195p |
| [ ] | 010 | `2026-12-30` (T4) | **P00-L03** GPU Setup & Cloud *(Đọc lướt cách dùng Colab/Kaggle T4 miễn phí)*<br>**P00-L04** APIs & Keys *(Đọc lướt quản lý API key & `.env`)*<br>**P00-L08** Editor Setup *(Đọc lướt cấu hình editor)*<br>**P00-L09** Data Management *(Đọc lướt tổ chức dataset)* | 180p |
| [ ] | 011 | `2026-12-31` (T5) | **P00-L12** Debugging & Profiling *(Đọc lướt debugging & profiling)*<br>↳ *Dùng 135p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 45p |

## Giai đoạn 1 · Phase 1 (Math Foundations) *(Ngày 012–017 · 15.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 012 | `2027-01-01` (T6) | **P01-L01** Linear Algebra Intuition<br>**P01-L02** Vectors, Matrices & Operations<br>**P01-L03** Matrix Transformations & Eigenvalues | 195p |
| [ ] | 013 | `2027-01-02` (T7) | **P01-L04** Calculus for ML — Derivatives & Gradients<br>**P01-L05** Chain Rule & Automatic Differentiation<br>**P01-L06** Probability & Distributions | 165p |
| [ ] | 014 | `2027-01-03` (CN) | **P01-L07** Bayes' Theorem & Statistical Thinking<br>**P01-L08** Optimization — Gradient Descent Family<br>**P01-L09** Information Theory — Entropy, KL Divergence | 195p |
| [ ] | 015 | `2027-01-04` (T2) | **P01-L10** Dimensionality Reduction — PCA, t-SNE, UMAP<br>**P01-L11** Singular Value Decomposition<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 016 | `2027-01-05` (T3) | **P01-L12** Tensor Operations<br>**P01-L13** Numerical Stability<br>**P01-L14** Norms & Distances | 165p |
| [ ] | 017 | `2027-01-06` (T4) | **P01-L15** Statistics for ML<br>↳ *Dùng 135p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 45p |

## Giai đoạn 1 · Phase 2 (ML Fundamentals) *(Ngày 018–025 · 20.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 018 | `2027-01-07` (T5) | **P02-L01** What Is Machine Learning — Types & Taxonomy<br>**P02-L02** Linear Regression from Scratch<br>**P02-L03** Logistic Regression & Classification | 195p |
| [ ] | 019 | `2027-01-08` (T6) | **P02-L04** Decision Trees & Random Forests<br>**P02-L05** Support Vector Machines<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 020 | `2027-01-09` (T7) | **P02-L06** K-Nearest Neighbors & Distance Metrics<br>**P02-L07** Unsupervised Learning — K-Means, DBSCAN<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 021 | `2027-01-10` (CN) | **P02-L08** Feature Engineering & Selection<br>**P02-L09** Model Evaluation — Metrics, Cross-Validation<br>**P02-L10** Bias, Variance & the Learning Curve | 195p |
| [ ] | 022 | `2027-01-11` (T2) | **P02-L11** Ensemble Methods — Boosting, Bagging, Stacking<br>**P02-L12** Hyperparameter Tuning & AutoML<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 023 | `2027-01-12` (T3) | **P02-L13** ML Pipelines & Experiment Tracking<br>**P02-L14** Naive Bayes — Multinomial, Gaussian, Bernoulli<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 024 | `2027-01-13` (T4) | **P02-L19** ML System Design — From Problem to Deployed Model<br>↳ *Dùng 70p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 110p |
| [ ] | 025 | `2027-01-14` (T5) | **P02-L20** Monitoring Models in Production — Data Drift and Concept Drift<br>↳ *Dùng 70p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 110p |

## Giai đoạn 1 · Phase 3 (Deep Learning Core) *(Ngày 026–030 · 14.5h)*

> **Nhắc nhở cá nhân (bắt đầu từ Ngày 026 · `2027-01-15`):** Học kèm playlist YouTube Deep Learning này: https://www.youtube.com/playlist?list=PLgPbN3w-ia_PeT1_c5jiLW3RJdR7853b9

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 026 | `2027-01-15` (T6) | **P03-L01** The Perceptron — Where It All Started<br>**P03-L02** Multi-Layer Networks & Forward Pass<br>**P03-L03** Backpropagation from Scratch<br>↳ *Nhắc học kèm playlist YouTube Deep Learning (link ở đầu chặng)* | 195p |
| [ ] | 027 | `2027-01-16` (T7) | **P03-L04** Activation Functions — ReLU, Sigmoid, GELU & Why<br>**P03-L05** Loss Functions — MSE, Cross-Entropy, Contrastive<br>**P03-L06** Optimizers — SGD, Momentum, Adam, AdamW | 165p |
| [ ] | 028 | `2027-01-17` (CN) | **P03-L07** Regularization — Dropout, Weight Decay, BatchNorm<br>**P03-L08** Weight Initialization & Training Stability<br>**P03-L09** Learning Rate Schedules & Warmup | 165p |
| [ ] | 029 | `2027-01-18` (T2) | **P03-L10** Build Your Own Mini Framework<br>**P03-L11** Introduction to PyTorch | 195p |
| [ ] | 030 | `2027-01-19` (T3) | **P03-L12** Introduction to JAX<br>**P03-L13** Debugging Neural Networks<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |

## Giai đoạn 2 · Phase 5 (NLP — Lõi) *(Ngày 031–035 · 14.8h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 031 | `2027-01-20` (T4) | **P05-L01** Text Processing — Tokenization, Stemming, Lemmatization<br>**P05-L02** Bag of Words, TF-IDF & Text Representation<br>**P05-L03** Word Embeddings — Word2Vec from Scratch | 195p |
| [ ] | 032 | `2027-01-21` (T5) | **P05-L04** GloVe, FastText & Subword Embeddings<br>**P05-L08** Text Classification — CNNs & RNNs for Text<br>**P05-L09** Sequence-to-Sequence Models | 195p |
| [ ] | 033 | `2027-01-22` (T6) | **P05-L10** Attention Mechanism — The Breakthrough<br>**P05-L14** Information Retrieval & Search<br>**P05-L19** Subword Tokenization — BPE, WordPiece, Unigram, SentencePiece | 180p |
| [ ] | 034 | `2027-01-23` (T7) | **P05-L20** Structured Outputs & Constrained Decoding<br>**P05-L21** NLI & Textual Entailment<br>**P05-L22** Embedding Models Deep Dive | 180p |
| [ ] | 035 | `2027-01-24` (CN) | **P05-L23** Chunking Strategies for RAG<br>**P05-L27** LLM Evaluation — RAGAS, DeepEval, G-Eval<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |

## Giai đoạn 2 · Phase 7 (Transformers Deep Dive) *(Ngày 036–041 · 16.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 036 | `2027-01-25` (T2) | **P07-L01** Why Transformers — The Problems with RNNs<br>**P07-L02** Self-Attention from Scratch<br>**P07-L03** Multi-Head Attention | 195p |
| [ ] | 037 | `2027-01-26` (T3) | **P07-L04** Positional Encoding — Sinusoidal, RoPE, ALiBi<br>**P07-L05** The Full Transformer — Encoder + Decoder<br>**P07-L06** BERT — Masked Language Modeling | 165p |
| [ ] | 038 | `2027-01-27` (T4) | **P07-L07** GPT — Causal Language Modeling<br>**P07-L08** T5, BART — Encoder-Decoder Models<br>**P07-L09** Vision Transformers (ViT) | 165p |
| [ ] | 039 | `2027-01-28` (T5) | **P07-L10** Audio Transformers — Whisper Architecture<br>**P07-L11** Mixture of Experts (MoE)<br>**P07-L12** KV Cache, Flash Attention & Inference Optimization | 165p |
| [ ] | 040 | `2027-01-29` (T6) | **P07-L13** Scaling Laws<br>**P07-L14** Build a Transformer from Scratch — The Capstone | 165p |
| [ ] | 041 | `2027-01-30` (T7) | **P07-L15** Attention Variants — Sliding Window, Sparse, Differential<br>**P07-L16** Speculative Decoding — Draft, Verify, Repeat<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |

## Giai đoạn 2 · Phase 9 (RL — Đệm cho RLHF) *(Ngày 042–043 · 5.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 042 | `2027-01-31` (CN) | **P09-L01** MDPs, States, Actions & Rewards<br>**P09-L04** Temporal Difference — Q-Learning, SARSA<br>**P09-L06** Policy Gradient Methods — REINFORCE | 195p |
| [ ] | 043 | `2027-02-01` (T2) | **P09-L08** Proximal Policy Optimization (PPO)<br>**P09-L09** Reward Modeling & RLHF<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |

## Giai đoạn 2 · Phase 10 (LLMs from Scratch) *(Ngày 044–050 · 20.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 044 | `2027-02-02` (T3) | **P10-L01** Tokenizers — BPE, WordPiece, SentencePiece<br>**P10-L02** Building a Tokenizer from Scratch<br>**P10-L03** Data Pipelines for Pre-Training | 195p |
| [ ] | 045 | `2027-02-03` (T4) | **P10-L04** Pre-Training a Mini GPT (124M)<br>**P10-L05** Scaling — Distributed Training, FSDP, DeepSpeed | 195p |
| [ ] | 046 | `2027-02-04` (T5) | **P10-L06** Instruction Tuning — SFT<br>**P10-L07** RLHF — Reward Model + PPO Training<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 047 | `2027-02-05` (T6) | **P10-L08** DPO — Direct Preference Optimization<br>**P10-L09** Constitutional AI & Self-Improvement<br>**P10-L10** Evaluation — Benchmarks, Evals, LM Harness | 195p |
| [ ] | 048 | `2027-02-06` (T7) | **P10-L11** Quantization — INT8, GPTQ, AWQ, GGUF<br>**P10-L12** Inference Optimization<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 049 | `2027-02-07` (CN) | **P10-L13** Building a Complete LLM Pipeline<br>**P10-L14** Open Models — Architecture Walkthroughs | 165p |
| [ ] | 050 | `2027-02-08` (T2) | **P10-L15** Speculative Decoding and EAGLE-3<br>**P10-L20** DeepSeek-V3 Architecture Walkthrough<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |

## Giai đoạn 3 · Phase 11 (LLM Engineering) *(Ngày 051–057 · 18.8h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 051 | `2027-02-09` (T3) | **P11-L01** Prompt Engineering — Techniques & Patterns<br>**P11-L02** Few-Shot, Chain-of-Thought, Tree-of-Thought<br>**P11-L03** Structured Outputs | 165p |
| [ ] | 052 | `2027-02-10` (T4) | **P11-L04** Embeddings & Vector Representations<br>**P11-L05** Context Engineering<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 053 | `2027-02-11` (T5) | **P11-L06** RAG — Retrieval-Augmented Generation<br>**P11-L07** Advanced RAG<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 054 | `2027-02-12` (T6) | **P11-L08** Fine-Tuning with LoRA & QLoRA<br>**P11-L09** Function Calling & Tool Use<br>**P11-L10** Evaluation & Testing LLM Applications | 195p |
| [ ] | 055 | `2027-02-13` (T7) | **P11-L11** Caching, Rate Limiting & Cost Optimization<br>**P11-L12** Guardrails, Safety & Content Filtering<br>↳ *Dùng 90p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 90p |
| [ ] | 056 | `2027-02-14` (CN) | **P11-L13** Building a Production LLM Application<br>**P11-L14** Model Context Protocol (MCP) | 195p |
| [ ] | 057 | `2027-02-15` (T2) | **P11-L15** Prompt Caching & Context Caching<br>**P11-L16** Agent State Machines — Graphs, Nodes, Checkpoints<br>**P11-L17** Agent Framework Tradeoffs | 180p |

## Giai đoạn 3 · Phase 13 (Tools, MCP & Agent Skills) *(Ngày 058–075 · 43.2h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 058 | `2027-02-16` (T3) | **P13-L01** The Tool Interface<br>**P13-L02** Function Calling Deep Dive<br>**P13-L03** Parallel and Streaming Tool Calls | 195p |
| [ ] | 059 | `2027-02-17` (T4) | **P13-L04** Structured Output<br>**P13-L05** Tool Schema Design<br>**P13-L06** MCP Fundamentals: Stateless Requests and JSON-RPC | 175p |
| [ ] | 060 | `2027-02-18` (T5) | **P13-L07** Building an MCP Server: Stateless Python and TypeScript<br>**P13-L08** Building an MCP Client: Discovery, Routing, and Dual-Era Fallback | 170p |
| [ ] | 061 | `2027-02-19` (T6) | **P13-L09** MCP Transports: stdio and Stateless Streamable HTTP<br>**P13-L10** MCP Resources and Prompts: Addressable Context for Stateless Servers<br>↳ *Dùng 55p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 125p |
| [ ] | 062 | `2027-02-20` (T7) | **P13-L11** MCP Model Input: Sampling Migration and Stateless MRTR<br>**P13-L12** Explicit Scope and Stateless Elicitation<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 063 | `2027-02-21` (CN) | **P13-L13** MCP Tasks Extension: Durable Work on a Stateless Core<br>**P13-L14** MCP Apps on the Stateless Protocol | 165p |
| [ ] | 064 | `2027-02-22` (T2) | **P13-L15** MCP Security: Poisoned Metadata, Routing, and MRTR State<br>**P13-L16** MCP Authorization: CIMD, Issuer Binding, PKCE, and Step-Up<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 065 | `2027-02-23` (T3) | **P13-L17** Stateless MCP Gateways and Registry Admission<br>**P13-L18** MCP Auth in Production: Issuer-Bound Enrollment and Tokens | 165p |
| [ ] | 066 | `2027-02-24` (T4) | **P13-L19** A2A Protocol<br>**P13-L20** OpenTelemetry GenAI<br>**P13-L21** LLM Routing Layer | 195p |
| [ ] | 067 | `2027-02-25` (T5) | **P13-L22** Agent Skills: Portable Contract and Runtime Boundary<br>↳ *Dùng 90p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 90p |
| [ ] | 068 | `2027-02-26` (T6) | **P13-L23** Capstone: Stateless Tool Ecosystem<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |
| [ ] | 069 | `2027-02-27` (T7) | **P13-L24** Skill Discovery and Progressive Disclosure<br>↳ *Dùng 75p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 105p |
| [ ] | 070 | `2027-02-28` (CN) | **P13-L25** Skill Invocation and Routing<br>↳ *Dùng 75p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 105p |
| [ ] | 071 | `2027-03-01` (T2) | **P13-L26** Skill Permissions, Sandboxes, and Trust<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |
| [ ] | 072 | `2027-03-02` (T3) | **P13-L27** Skill Evals, Packaging, and Portability<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 073 | `2027-03-03` (T4) | **P13-L28** MCP Tool Contracts and Content<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |
| [ ] | 074 | `2027-03-04` (T5) | **P13-L29** MCP Reliability, Cancellation, and Flow Control<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |
| [ ] | 075 | `2027-03-05` (T6) | **P13-L30** MCP Registry Supply Chain: Admission, Drift, and Rollback<br>**P13-L31** MCP Conformance Engineering: Versioning, Evidence, and Operations | 190p |

## Giai đoạn 3 · Phase 14 (Agent Engineering) *(Ngày 076–096 · 56.4h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 076 | `2027-03-06` (T7) | **P14-L01** The Agent Loop<br>**P14-L02** ReWOO and Plan-and-Execute<br>**P14-L03** Reflexion and Verbal Reinforcement Learning | 180p |
| [ ] | 077 | `2027-03-07` (CN) | **P14-L04** Tree of Thoughts and LATS<br>**P14-L05** Self-Refine and CRITIC<br>**P14-L06** Tool Use and Function Calling | 195p |
| [ ] | 078 | `2027-03-08` (T2) | **P14-L07** Agent Memory — Virtual Context and Memory Paging<br>**P14-L08** Memory Blocks and Sleep-Time Compute<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 079 | `2027-03-09` (T3) | **P14-L09** Hybrid Memory — Vector + Graph + KV<br>**P14-L10** Skill Libraries and Lifelong Learning (Voyager)<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 080 | `2027-03-10` (T4) | **P14-L11** Planning with HTN and Evolutionary Search<br>**P14-L12** Anthropic's Workflow Patterns<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 081 | `2027-03-11` (T5) | **P14-L13** Stateful Graph Orchestration — Durable Execution and Checkpoints<br>**P14-L14** The Actor Model for Agents<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 082 | `2027-03-12` (T6) | **P14-L15** Role-Based Agent Teams — Roles, Tasks, Processes<br>**P14-L16** OpenAI Agents SDK — Handoffs, Guardrails, Tracing<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 083 | `2027-03-13` (T7) | **P14-L17** The Harness as a Library — Subagents and Session Store<br>**P14-L18** Production Agent Runtimes<br>**P14-L19** Benchmarks — SWE-bench, GAIA, AgentBench | 180p |
| [ ] | 084 | `2027-03-14` (CN) | **P14-L20** Benchmarks — WebArena and OSWorld<br>**P14-L21** Computer Use — Claude, OpenAI CUA, Gemini<br>**P14-L22** Voice Agents — Pipecat and LiveKit | 180p |
| [ ] | 085 | `2027-03-15` (T2) | **P14-L23** OpenTelemetry GenAI Semantic Conventions<br>**P14-L24** Agent Observability — Langfuse, Phoenix, Opik<br>**P14-L25** Multi-Agent Debate and Collaboration | 165p |
| [ ] | 086 | `2027-03-16` (T3) | **P14-L26** Failure Modes — Why Agents Break<br>**P14-L27** Prompt Injection and the PVE Defense<br>**P14-L28** Orchestration Patterns — Supervisor, Swarm, Hierarchical | 195p |
| [ ] | 087 | `2027-03-17` (T4) | **P14-L29** Production Runtimes — Queue, Event, Cron<br>**P14-L30** Eval-Driven Agent Development<br>**P14-L31** Agent Workbench: Why Capable Models Still Fail | 165p |
| [ ] | 088 | `2027-03-18` (T5) | **P14-L32** The Minimal Agent Workbench<br>**P14-L33** Agent Instructions as Executable Constraints<br>**P14-L34** Repo Memory and Durable State<br>↳ *Dùng 25p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 155p |
| [ ] | 089 | `2027-03-19` (T6) | **P14-L35** Initialization Scripts for Agents<br>**P14-L36** Scope Contracts and Task Boundaries<br>**P14-L37** Runtime Feedback Loops<br>↳ *Dùng 35p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 145p |
| [ ] | 090 | `2027-03-20` (T7) | **P14-L38** Verification Gates<br>**P14-L39** Reviewer Agent: Separate Builder from Marker<br>**P14-L40** Multi-Session Handoff | 160p |
| [ ] | 091 | `2027-03-21` (CN) | **P14-L41** The Workbench on a Real Repo<br>**P14-L42** Capstone: Ship a Reusable Agent Workbench Pack<br>**P14-L43** Frame the Task Before the Agent Writes Code | 195p |
| [ ] | 092 | `2027-03-22` (T2) | **P14-L44** Build an Evidence-Backed Execution Plan<br>**P14-L45** Delegate Agent Work with Isolation and Merge Contracts<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 093 | `2027-03-23` (T3) | **P14-L46** Turn Every Agent Correction into a System Improvement<br>**P14-L47** Define the Outcome Before You Choose the Output<br>**P14-L48** Discover the Workflow People Actually Perform | 195p |
| [ ] | 094 | `2027-03-24` (T4) | **P14-L49** Map Assumptions and Resolve the Riskiest One First<br>**P14-L50** Choose the Smallest Slice That Can Change the Decision<br>↳ *Dùng 50p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 130p |
| [ ] | 095 | `2027-03-25` (T5) | **P14-L51** Write Specifications That Preserve Judgment<br>**P14-L52** Design Success Metrics Before the Result Exists<br>↳ *Dùng 35p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 145p |
| [ ] | 096 | `2027-03-26` (T6) | **P14-L53** Choose Prototype, Pilot, or Production Deliberately<br>**P14-L54** Build a Feedback Ratchet with Ownership and Retirement<br>↳ *Dùng 35p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 145p |

## Giai đoạn 4 · Phase 15 (Autonomous — Chọn lọc) *(Ngày 097–099 · 6.5h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 097 | `2027-03-27` (T7) | **P15-L10** Permission Modes for Autonomous Agents<br>**P15-L11** Browser Agents and Indirect Prompt Injection<br>**P15-L12** Durable Execution for Long-Running Agents<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 098 | `2027-03-28` (CN) | **P15-L13** Action Budgets, Iteration Caps, Cost Governors<br>**P15-L14** Kill Switches, Circuit Breakers, Canary Tokens<br>**P15-L15** HITL — Propose-Then-Commit | 180p |
| [ ] | 099 | `2027-03-29` (T2) | **P15-L16** Checkpoints and Rollback<br>↳ *Dùng 120p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 60p |

## Giai đoạn 4 · Phase 16 (Multi-Agent — Chọn lọc) *(Ngày 100–102 · 8.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 100 | `2027-03-30` (T3) | **P16-L01** Why Multi-Agent<br>**P16-L05** Supervisor / Orchestrator-Worker Pattern<br>**P16-L08** Role Specialization — Planner / Critic / Executor / Verifier | 195p |
| [ ] | 101 | `2027-03-31` (T4) | **P16-L11** Handoffs and Routines (Stateless Orchestration)<br>**P16-L12** A2A — The Agent-to-Agent Protocol<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 102 | `2027-04-01` (T5) | **P16-L22** Production Scaling — Queues, Checkpoints, Durability<br>**P16-L23** Failure Modes — MAST, Groupthink, Monoculture, Cascading<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |

## Giai đoạn 4 · Docker & Linux (từ Phase 0) *(Ngày 103–103 · 2.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 103 | `2027-04-02` (T6) | **P00-L07** Docker for AI<br>**P00-L11** Linux for AI<br>↳ *Dùng 60p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 120p |

## Giai đoạn 4 · Phase 17 (Infra & Prod — Chọn lọc) *(Ngày 104–107 · 10.8h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 104 | `2027-04-03` (T7) | **P17-L04** Serving Engine Internals — PagedAttention, Continuous Batching, Chunked Prefill<br>**P17-L08** Inference Metrics — TTFT, TPOT, ITL, Goodput, P99<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |
| [ ] | 105 | `2027-04-04` (CN) | **P17-L09** Production Quantization — AWQ, GPTQ, GGUF, FP8, NVFP4<br>**P17-L13** LLM Observability Stack Selection<br>**P17-L14** Prompt Caching and Semantic Caching Economics | 195p |
| [ ] | 106 | `2027-04-05` (T2) | **P17-L16** Model Routing as a Cost-Reduction Primitive<br>**P17-L19** AI Gateways — LiteLLM, Portkey, Kong, Bifrost<br>**P17-L25** Security — Secrets, PII Scrubbing, Audit Logs | 180p |
| [ ] | 107 | `2027-04-06` (T3) | **P17-L28** Self-Hosted Serving Selection — Matching Engine to Hardware and Scale<br>**P17-L29** Model Demo Interfaces — From a Function to a Shareable App<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |

## Giai đoạn 4 · Phase 18 (Safety & Alignment — Chọn lọc) *(Ngày 108–110 · 7.8h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 108 | `2027-04-07` (T4) | **P18-L02** Reward Hacking & Goodhart's Law<br>**P18-L03** Direct Preference Optimization Family<br>**P18-L05** Constitutional AI & RLAIF | 180p |
| [ ] | 109 | `2027-04-08` (T5) | **P18-L12** Red-Teaming — PAIR & Automated Attacks<br>**P18-L15** Indirect Prompt Injection<br>↳ *Dùng 30p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 150p |
| [ ] | 110 | `2027-04-09` (T6) | **P18-L16** Red-Team Tooling — Garak, Llama Guard, PyRIT<br>**P18-L29** Moderation Systems — OpenAI, Perspective, Llama Guard<br>↳ *Dùng 45p còn lại: tự gõ lại code / luyện `practice/` / ôn bài cũ* | 135p |

## Giai đoạn 4 · Capstone 1 (RAG over Codebase) *(Ngày 111–120 · 30.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 111 | `2027-04-10` (T7) | **CAP1 (1/10)** P19-02 RAG over Codebase — Đọc đề bài, thiết kế kiến trúc & dựng khung repo | 180p |
| [ ] | 112 | `2027-04-11` (CN) | **CAP1 (2/10)** P19-02 RAG over Codebase — Code bộ quét & phân tích cú pháp mã nguồn (AST/chunking) | 180p |
| [ ] | 113 | `2027-04-12` (T2) | **CAP1 (3/10)** P19-02 RAG over Codebase — Tạo embedding & lưu chỉ mục vector | 180p |
| [ ] | 114 | `2027-04-13` (T3) | **CAP1 (4/10)** P19-02 RAG over Codebase — Tìm kiếm lai (hybrid BM25 + semantic vector) | 180p |
| [ ] | 115 | `2027-04-14` (T4) | **CAP1 (5/10)** P19-02 RAG over Codebase — Reranking & trích xuất đúng đoạn code kèm đường dẫn/dòng | 180p |
| [ ] | 116 | `2027-04-15` (T5) | **CAP1 (6/10)** P19-02 RAG over Codebase — Tích hợp LLM sinh câu trả lời có trích dẫn (citations) | 180p |
| [ ] | 117 | `2027-04-16` (T6) | **CAP1 (7/10)** P19-02 RAG over Codebase — Hỗ trợ truy vấn xuyên nhiều repository (cross-repo) | 180p |
| [ ] | 118 | `2027-04-17` (T7) | **CAP1 (8/10)** P19-02 RAG over Codebase — Xây bộ câu hỏi kiểm thử & chạy eval (Recall@k, độ chính xác) | 180p |
| [ ] | 119 | `2027-04-18` (CN) | **CAP1 (9/10)** P19-02 RAG over Codebase — Tối ưu tốc độ, caching & xử lý lỗi cạnh biên | 180p |
| [ ] | 120 | `2027-04-19` (T2) | **CAP1 (10/10)** P19-02 RAG over Codebase — Đóng gói CLI/UI demo, viết README & chốt portfolio | 180p |

## Giai đoạn 4 · Capstone 2 (Terminal Coding Agent) *(Ngày 121–132 · 36.0h)*

| Xong | Ngày | Lịch | Cột mốc cần hoàn thành trong 3 giờ | Ước tính |
|:---:|---:|---|---|---:|
| [ ] | 121 | `2027-04-20` (T3) | **CAP2 (1/12)** P19-01 Terminal-Native Coding Agent — Đọc đề bài, thiết kế vòng lặp Agent & hợp đồng tool | 180p |
| [ ] | 122 | `2027-04-21` (T4) | **CAP2 (2/12)** P19-01 Terminal-Native Coding Agent — Xây tool registry có kiểm tra schema JSON | 180p |
| [ ] | 123 | `2027-04-22` (T5) | **CAP2 (3/12)** P19-01 Terminal-Native Coding Agent — Xây tool đọc/tìm kiếm file trong repo an toàn | 180p |
| [ ] | 124 | `2027-04-23` (T6) | **CAP2 (4/12)** P19-01 Terminal-Native Coding Agent — Xây tool sửa file (diff/patch) & kiểm soát phạm vi | 180p |
| [ ] | 125 | `2027-04-24` (T7) | **CAP2 (5/12)** P19-01 Terminal-Native Coding Agent — Xây sandbox chạy lệnh shell kèm denylist & timeout | 180p |
| [ ] | 126 | `2027-04-25` (CN) | **CAP2 (6/12)** P19-01 Terminal-Native Coding Agent — Vòng lặp Plan → Execute → Verify cơ bản | 180p |
| [ ] | 127 | `2027-04-26` (T2) | **CAP2 (7/12)** P19-01 Terminal-Native Coding Agent — Quản lý ngữ cảnh, tóm tắt lịch sử & giới hạn ngân sách bước | 180p |
| [ ] | 128 | `2027-04-27` (T3) | **CAP2 (8/12)** P19-01 Terminal-Native Coding Agent — Cơ chế xin phép người dùng (HITL) & rollback khi lỗi | 180p |
| [ ] | 129 | `2027-04-28` (T4) | **CAP2 (9/12)** P19-01 Terminal-Native Coding Agent — Thêm logging/observability để soi từng bước agent nghĩ | 180p |
| [ ] | 130 | `2027-04-29` (T5) | **CAP2 (10/12)** P19-01 Terminal-Native Coding Agent — Xây tập bài test thực tế & chấm điểm tự động (eval harness) | 180p |
| [ ] | 131 | `2027-04-30` (T6) | **CAP2 (11/12)** P19-01 Terminal-Native Coding Agent — Chạy thử trên bug thật, sửa các lỗi vòng lặp/ảo giác | 180p |
| [ ] | 132 | `2027-05-01` (T7) | **CAP2 (12/12)** P19-01 Terminal-Native Coding Agent — Đóng gói, viết tài liệu demo & tổng kết toàn hành trình | 180p |
