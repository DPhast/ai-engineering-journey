# Không gian thực hành cá nhân (`my-practice`)

Thư mục này tách biệt hoàn toàn với repo giáo trình `../ai-engineering-from-scratch` để bạn:
- Tự do gõ lại code, làm bài tập, thử nghiệm và ghi chú mà **không làm bẩn lịch sử git** của repo giáo trình (sau này dễ `git pull` cập nhật bài mới).
- Lưu lại "bằng chứng học tập" (code tự viết, output đã chạy, ghi chú bằng lời của mình) theo từng phase.

## Quy ước thư mục gợi ý

```text
my-practice/
├── 00-python-basics/      # Tuần 1–2: 7 buổi Python vỡ lòng trước khi vào Phase 0–1
├── phase-00-tooling/      # Bài tập & ghi chú Phase 0
├── phase-01-math/         # Tự gõ lại vector, ma trận, đạo hàm, gradient descent...
├── phase-02-ml/           # Tự cài linear/logistic regression, decision tree...
├── phase-03-dl/           # Perceptron, backprop, mini-framework, PyTorch...
└── ...
```

## Lệnh chạy nhanh từ Windows PowerShell

```powershell
# Chạy file thực hành của bạn
python d:\AI_Engineer\my-practice\00-python-basics\day01_hello_ai.py

# Chạy file code mẫu từ repo giáo trình (luôn cd vào thư mục gốc của repo)
cd d:\AI_Engineer\ai-engineering-from-scratch
python phases/01-math-foundations/01-linear-algebra-intuition/code/vectors.py
```
