# My AI Engineering Path — Học từ con số 0
<!-- Tương thích với bộ skill học tập của ai-engineering-from-scratch
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
Học **AI Engineering bài bản từ con số 0** (bắt đầu từ nền tảng lập trình Python cơ bản) đi theo trục gốc lên ngọn:
**Python & Công cụ → Toán nền tảng → Machine Learning → Deep Learning → NLP & Transformer → LLMs từ gốc → LLM Engineering & MCP → AI Agents → Production & Capstone**.

Mục tiêu: Hiểu bản chất thuật toán bằng cách tự cài đặt từ đầu (không chỉ gọi API), xây thói quen đọc-code-chạy-ghi chú đều đặn **1–2 giờ mỗi ngày**.

## Placement
- Date: 2026-12-17
- Score: `self-selected` (Người mới bắt đầu từ con số 0 về lập trình & AI/ML)
- Entry point: **Bước đệm Python (Ngày 001–007) + Phase 0: Setup & Tooling (Ngày 008–011)**
- Pace: **~21 giờ/tuần (3 giờ/ngày, không ngày nghỉ)** · Bắt đầu `2026-12-21` → Xong trục chính kèm 2 Capstone dự kiến `2027-05-01` (**132 ngày**, chi tiết tại [`DAILY-SCHEDULE.md`](./DAILY-SCHEDULE.md))
- Machine: Windows · Python 3.13.3 · `uv` 0.12 · Git 2.46 · Node 24 · Docker 28 · **NVIDIA RTX 2050 (4 GB VRAM)**

---

## Nhịp học chuẩn mỗi buổi (1–2 giờ)

Mỗi buổi học chỉ cần đi hết **1 bài nhỏ** (hoặc nửa bài nếu bài dài > 90 phút) theo đúng 5 bước:

1. **Đọc hiểu (20–30 phút):** Mở `docs/en.md` của bài học (hoặc đọc bản web tại [aiengineeringfromscratch.com](https://aiengineeringfromscratch.com) cho có hình động trực quan). Ghi lại 3 ý chính bằng lời của mình vào `my-practice/`.
2. **Tự gõ lại code (30–45 phút):** Không copy-paste. Tự gõ phần cốt lõi vào `d:\AI_Engineer\my-practice\` rồi chạy thử.
3. **Chạy code gốc từ thư mục repo (10 phút):** Chạy lệnh từ `d:\AI_Engineer\ai-engineering-from-scratch` để đối chiếu kết quả.
4. **Thử thay đổi nhỏ (10–15 phút):** Đổi tham số (ví dụ `learning_rate`, số chiều vector, input) và giải thích được vì sao output thay đổi.
5. **Làm quiz & ghi nhật ký (10 phút):** Làm câu hỏi trong `quiz.json` (hoặc nhờ AI chấm) rồi ghi 1 dòng vào mục `Progress log` bên dưới.

> **Lưu ý phần cứng (RTX 2050 — 4 GB VRAM):**
> - **Giai đoạn 0–2 (Python, Toán, ML, Deep Learning cơ bản, mạng nhỏ trên PyTorch):** Chạy hoàn toàn mượt trên CPU hoặc RTX 2050 4 GB của máy.
> - **Giai đoạn 3+ (Train/Fine-tune LLM, Diffusion, model > 3B tham số):** 4 GB VRAM không đủ để fine-tune cục bộ — lúc đó chuyển sang **Google Colab / Kaggle (GPU T4 miễn phí)** hoặc gọi API/dùng model lượng tử hóa nhỏ (1B–3B) trên Ollama.

---

## Bản đồ 4 Giai đoạn (Trục chính từ gốc lên ngọn)

Repo gốc có **542 bài học** (~1.170+ giờ nếu làm hết mọi nhánh và 85 bài Capstone). Để **không bị ngợp** với quỹ thời gian 1–2 giờ/ngày, hãy đi theo **Trục chính (Core Spine)** trước — các nhánh CV / Speech / GenAI / Multimodal / Reverse Engineering để sang phần mở rộng sau khi vững trục chính.

### Giai đoạn 0 — Bước đệm Python & Công cụ (Tuần 1–4 · ~30 giờ)
- **Tuần 1–2 (Python vỡ lòng):** Hoàn thành 7 buổi trong [`my-practice/00-python-basics/README.md`](./my-practice/00-python-basics/README.md) để nắm chắc biến, điều kiện, vòng lặp, hàm, `list`/`dict`/`tuple`/`set`, đọc file, `class`/`dataclass`.
- **Tuần 3–4 (Phase 0 — Setup & Tooling):** Học các bài thiết yếu trước:
  1. `phases/00-setup-and-tooling/01-dev-environment` (đã verify pass trên máy)
  2. `phases/00-setup-and-tooling/10-terminal-and-shell` (làm chủ PowerShell / terminal)
  3. `phases/00-setup-and-tooling/02-git-and-collaboration` (lưu lịch sử code & đẩy lên GitHub)
  4. `phases/00-setup-and-tooling/06-python-environments` (dùng `uv` quản lý môi trường sạch)
  5. `phases/00-setup-and-tooling/05-jupyter-notebooks` (chạy thử nghiệm trực quan)
  6. `phases/00-setup-and-tooling/13-python-for-ai-engineering` *(bài cực quan trọng: các mẫu code Python xuất hiện trong 541 file bài học + NumPy)*
  7. *(Đọc nhanh / làm khi cần)* `03-gpu-setup-and-cloud`, `04-apis-and-keys`, `08-editor-setup`, `09-data-management`, `12-debugging-and-profiling` *(bài `07-docker-for-ai` và `11-linux-for-ai` có thể để sang Giai đoạn 3)*.

### Giai đoạn 1 — Toán, ML cổ điển & Deep Learning từ gốc (Tháng 2–4 · ~64 giờ)
- **Phase 1 — Math Foundations (~23h):** Ưu tiên học kỹ bài `01–15` (Đại số tuyến tính, Đạo hàm & Chain Rule, Xác suất & Bayes, Gradient Descent, Information Theory, PCA/SVD, Tensor, Numerical Stability, Norms, Statistics). Các bài `16–22` (Sampling, Convex Opt, Complex/Fourier, Graph, Stochastic) học thêm hoặc quay lại khi cần.
- **Phase 2 — ML Fundamentals (~26h):** Tự code từ đầu Linear Regression, Logistic Regression, Decision Trees, SVM, KNN, K-Means, Evaluation & Bias-Variance, Ensembles, ML Pipelines (`01–14`, `19–20`).
- **Phase 3 — Deep Learning Core (~15h):** **Học toàn bộ 13 bài!** Tự xây Perceptron → MLP → Backpropagation từ đầu → Optimizers (AdamW) → Regularization → **Mini Framework của riêng mình** → nhập môn **PyTorch** (bắt đầu tận dụng GPU RTX 2050).
- **Luyện tay kèm theo (`ai-engineering-from-scratch/practice/`):** `pairwise-distances`, `gradient-descent-linear-regression`, `logistic-regression`, `gini-best-split`, `kmeans-step`, `mlp-backprop`, `adam-step`, `batch-norm`, `inverted-dropout`, `train-xor-mlp`, `train-spirals-mlp`.

### Giai đoạn 2 — NLP, Transformer & LLMs từ gốc (Tháng 5–7 · ~75 giờ)
- **Phase 5 — NLP (~30h, học chọn lọc lõi ~18h):** Bài `01–04` (Tokenization, TF-IDF, Word2Vec), `08–10` (RNN/Seq2Seq/Attention), `14` (Search/IR), `19–23` (BPE/Subword, Structured Outputs, Embeddings, Chunking), `27` (Eval).
- **Phase 7 — Transformers Deep Dive (~14h):** **Học toàn bộ 16 bài!** Self-Attention, Multi-Head Attention, RoPE, Full Transformer, BERT/GPT, MoE, KV Cache & Flash Attention, Speculative Decoding.
- *(Đệm ngắn ~6h)* **Phase 9 — Reinforcement Learning:** Bài `01` (MDP), `04` (Q-Learning), `06` (Policy Gradient), `08` (PPO), `09` (Reward Modeling & RLHF) để hiểu nền tảng alignment LLM.
- **Phase 10 — LLMs from Scratch (~26h):** Xây Tokenizer BPE, Data Pipeline, Pre-train Mini-GPT, SFT, RLHF/DPO, Quantization, Inference Optimization, đọc kiến trúc mở (DeepSeek-V3...).
- **Luyện tay kèm theo (`practice/`):** `bpe-merge-step`, `scaled-dot-product-attention`, `multi-head-split-merge`, `rope`, `kv-cache-append`, `flash-attention-online-softmax`, `lora-forward`, `dpo-loss`, `int8-quantization`, `top-k-top-p-sampling`.

### Giai đoạn 3 — LLM Engineering, Tools/MCP & AI Agents (Tháng 8–10 · ~100 giờ)
- **Phase 11 — LLM Engineering (~19h):** Toàn bộ 17 bài (Prompting, CoT, Structured Output, Context Engineering, RAG & Advanced RAG, LoRA/QLoRA, Function Calling, Eval, Caching/Cost, Guardrails, MCP, Agent State Machines).
- **Phase 13 — Tools & Protocols (~35h, theo trục chính):**
  - Tool Interface & Schema (`01–05`)
  - Lộ trình MCP chuẩn (`06–18`, `28–31`)
  - A2A & OTel GenAI (`19–21`) + Agent Skills (`22`, `24–27`)
  - *(Bỏ qua nhánh Reverse Engineering `32–45` trừ khi muốn nghiên cứu bảo mật/binary)*
- **Phase 14 — Agent Engineering (~55h):** Agent Loop, ReWOO, Reflexion, Memory (MemGPT/Mem0), Frameworks & SDKs, Failure Modes, Prompt Injection, Eval-Driven Agents, Agent Workbench.
- **Dự án có grader (`projects/`):** `retrieval-evaluation-lab` (Python), `tiny-coding-agent`, `llm-gateway-with-fallbacks`, `doc-qa-with-citations`.
- **Kết hợp `DPhast/ai-engineering-hub` (nếu muốn làm sản phẩm thực tế):** Lúc này bạn đã đủ gốc để mở các dự án RAG / MCP / Multi-Agent / NotebookLM clone trong `ai-engineering-hub` và hiểu rõ từng dòng framework đang làm gì bên dưới.

### Giai đoạn 4 — Production, Safety, Capstone & Mở rộng (Tháng 11+)
- Chọn lọc **Phase 15–18** (Autonomous Systems, Multi-Agent, vLLM/SGLang Serving & Production Infra, Ethics/Safety) + đọc các `manuals/` tương ứng (`vllm-101`, `sglang-101`, `langchain-101`).
- Hoàn thiện **1–2 Capstone lớn** trong **Phase 19** (ví dụ: *End-to-End RAG System*, *Agent Harness*, hoặc *Build GPT & Fine-tune*).
- Học thêm các **nhánh chuyên biệt** tùy hướng nghề nghiệp: `Phase 4` (Computer Vision), `Phase 6` (Speech & Audio), `Phase 8` (Generative AI / Diffusion), `Phase 12` (Multimodal AI).

---

## Path

| Phase | Name | Role | Status | Est. hours (Full) |
|-------|------|------|--------|-------------------|
| 00 | Setup & Tooling (+ Bước đệm Python) | Trục chính | Do | ~16h (+15h Python cơ bản) |
| 01 | Math Foundations | Trục chính | Do | ~23h |
| 02 | ML Fundamentals | Trục chính | Do | ~26h |
| 03 | Deep Learning Core | Trục chính | Do | ~15h |
| 04 | Computer Vision | Nhánh mở rộng | Skip *(học sau)* | ~27h |
| 05 | NLP — Foundations to Advanced | Trục chính | Do | ~30h |
| 06 | Speech & Audio | Nhánh mở rộng | Skip *(học sau)* | ~18h |
| 07 | Transformers Deep Dive | Trục chính | Do | ~14h |
| 08 | Generative AI | Nhánh mở rộng | Skip *(học sau)* | ~14h |
| 09 | Reinforcement Learning | Đệm cho LLM/RLHF | Review *(chọn lọc)* | ~13h |
| 10 | LLMs from Scratch | Trục chính | Do | ~26h |
| 11 | LLM Engineering | Trục chính | Do | ~19h |
| 12 | Multimodal AI | Nhánh mở rộng | Skip *(học sau)* | ~65h |
| 13 | Tools & Protocols | Trục chính *(bỏ nhánh RE)* | Do | ~76h *(~35h trục chính)* |
| 14 | Agent Engineering | Trục chính | Do | ~55h |
| 15 | Autonomous Systems | Nâng cao | Do *(chọn lọc)* | ~20h |
| 16 | Multi-Agent & Swarms | Nâng cao | Do *(chọn lọc)* | ~28h |
| 17 | Infrastructure & Production | Nâng cao | Do *(chọn lọc)* | ~34h |
| 18 | Ethics, Safety & Alignment | Nâng cao | Do *(chọn lọc)* | ~31h |
| 19 | Capstone Projects | Tổng kết | Do *(chọn 1–2 dự án)* | ~620h *(~40–80h chọn lọc)* |

---

## Kế hoạch 14 ngày đầu tiên (3 giờ/ngày · Không ngày nghỉ)

> Bản đầy đủ **132 ngày liên tục** (`2026-12-21` → `2027-05-01`): xem [`DAILY-SCHEDULE.md`](./DAILY-SCHEDULE.md).

| Ngày | Lịch | Nội dung (mục tiêu 3 giờ) | Nguồn / File thực hành | Trạng thái |
|------|------|---------------------------|------------------------|------------|
| 01 | `2026-12-21` | **PY-01:** Biến, kiểu dữ liệu, phép toán, f-string & neuron tuyến tính | `my-practice/00-python-basics/Day01/` | [x] |
| 02 | `2026-12-22` | **PY-02:** Điều kiện `if/elif/else` & vòng lặp `for/while` | `my-practice/00-python-basics/Day02/` | [x] |
| 03 | `2026-12-23` | **PY-03:** Hàm (`def`), tham số mặc định, `return` & type hints | `my-practice/00-python-basics/Day03/` | [x] |
| 04 | `2026-12-24` | **PY-04:** `list`, `tuple`, `dict`, `set` & list comprehension | `my-practice/00-python-basics/Day04/` | [x] |
| 05 | `2026-12-25` | **PY-05:** Đọc/ghi file text, CSV, JSON & `try/except` | `my-practice/00-python-basics/Day05/` | [x] |
| 06 | `2026-12-26` | **PY-06:** `class`, `@dataclass` & tổ chức module | `my-practice/00-python-basics/day06_classes.py` | [ ] |
| 07 | `2026-12-27` | **PY-07:** Tổng hợp Tuần 1 & nhập môn NumPy | `my-practice/00-python-basics/day07_numpy_intro.py` | [ ] |
| 08 | `2026-12-28` | **P00:** L01 (ôn nhanh), L10 Terminal, L02 Git, L06 `uv` | `phases/00-setup-and-tooling/` | [ ] |
| 09 | `2026-12-29` | **P00:** L05 Jupyter & L13 Python for AI Engineering | `phases/00-setup-and-tooling/` | [ ] |
| 10 | `2026-12-30` | **P00:** Đọc lướt L03 GPU/Cloud, L04 APIs, L08 Editor, L09 Data | `phases/00-setup-and-tooling/` | [ ] |
| 11 | `2026-12-31` | **P00:** L12 Debugging + tổng kết Phase 0 & ôn tập (135p) | `phases/00-setup-and-tooling/` | [ ] |
| 12 | `2027-01-01` | **P01:** L01 Linear Algebra, L02 Vectors/Matrices, L03 Eigenvalues | `phases/01-math-foundations/` | [ ] |
| 13 | `2027-01-02` | **P01:** L04 Calculus, L05 Chain Rule/Autodiff, L06 Probability | `phases/01-math-foundations/` | [ ] |
| 14 | `2027-01-03` | **P01:** L07 Bayes, L08 Gradient Descent, L09 Info Theory | `phases/01-math-foundations/` | [ ] |

---

## Tài nguyên bổ sung theo chặng
- **Phase 3 — Deep Learning Core (Ngày 026–030 · bắt đầu `2027-01-15`):** **Nhắc người học mở kèm playlist YouTube:** https://www.youtube.com/playlist?list=PLgPbN3w-ia_PeT1_c5jiLW3RJdR7853b9

## Progress log

| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-12-17 | Setup Workspace & `verify.py --route beginner` | — | Đã clone repo, kiểm tra môi trường đạt 2/2 (Python 3.13, Git, uv, NumPy, Matplotlib, RTX 2050 4GB). |
| 2026-12-21 | PY-01 (Day01 — 6/6 file) | 2/3 | Hoàn thành trọn 6/6 bài thực hành (tự tách thư mục `Day01/`); đã hiểu lỗi hoa/thường `doF` và sai số dấu phẩy động. Cần ôn lại thứ tự ưu tiên `/` và `*`. |
| 2026-12-22 | PY-02 (Day02 — 4/4 file) | 2/3 | Hoàn thành 4/4 bài (tự dùng trước `list.append()`, vòng lặp lồng nhau & quét threshold); đã sửa lỗi f-string & thêm chốt 20 vòng. Đã qua warm-up `/` vs `*` và `(-3.0)**2`. Cần ôn `and` vs `or` trong điều kiện dừng `while`. |
| 2026-12-23 | PY-03 (Day03 — 4/4 file) | 3/3 | Đạt điểm tuyệt đối 3/3! Chạy sạch cả 4 bài hàm/unpacking/chặn `high==low`; đã chinh phục dứt điểm `or` vs `and`, `print()` vs `return` (`None`), và `step < max_steps`. |
| 2026-12-24 | PY-04 (Day04 — 4/4 file) | 3/3 | Đạt điểm tuyệt đối 3/3 lần 2 liên tiếp! Hoàn thành dot product (phát hiện bẫy `0,5` + `zip()` và áp dụng ngay `strict=True`), Bag-of-Words, list comprehension (`enumerate start=1`) và copy trap. |
| 2026-12-25 | PY-05 (Day05 — 4/4 file) | 3/3 | Đạt điểm tuyệt đối 3/3 lần 3 liên tiếp! Hoàn thành JSON config, CSV bẩn + `try/except ValueError`, nối log text và `load_json_safe` test đủ 3 trường hợp (đã chỉnh `open(csv_path, ...)` và dọn file rác). |
| 2026-12-26 | PY-06 (Day06 — bản mẫu giữ chuỗi) | — | Hoàn thiện khung `models.py` + 3 bài `Day06/` sát giờ 00:00 để giữ chuỗi GitHub; chưa tick `[x]`, chờ tự ôn, làm lại và trả lời câu dự đoán + quiz ngày `2026-12-27`. |

## Review queue
- **PY-06** — Tự ôn lại và tự gõ lại `models.py`, `day06_bai1_baseline.py`, `day06_bai2_neuron_class.py`, `day06_bai3_dataclass_config.py` + trả lời câu dự đoán `Counter` & quiz chốt PY-06 (`2026-12-27`).
