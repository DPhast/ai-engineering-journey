# Bước đệm Python vỡ lòng (7 buổi · 1–2 giờ/buổi)

Bộ 7 buổi này được thiết kế để lấp đúng phần kiến thức lập trình nền tảng **trước khi** bạn học bài [`13-python-for-ai-engineering`](../../ai-engineering-from-scratch/phases/00-setup-and-tooling/13-python-for-ai-engineering/docs/en.md) và `Phase 1: Math Foundations`.

Mỗi buổi hãy tạo một file mới (`day01_...py`, `day02_...py`, ...) ngay trong thư mục này, tự gõ code và chạy bằng lệnh `python <ten_file>.py`.

---

## Buổi 1 — Biến, Kiểu dữ liệu & Phép toán (`day01_hello_ai.py`)
- **Kiến thức cốt lõi:** `int`, `float`, `str`, `bool`, phép toán (`+ - * / // % **`), `print()`, f-string (`f"loss = {loss:.4f}"`).
- **Thực hành:** Chạy file mẫu [`day01_hello_ai.py`](./day01_hello_ai.py) đã tạo sẵn, sau đó tự sửa để tính điểm trung bình của 3 môn và làm tròn 2 chữ số thập phân.
- **Đạt yêu cầu khi:** Hiểu sự khác nhau giữa `7 / 2` (`3.5`) và `7 // 2` (`3`), và biết in biến gọn gàng bằng f-string.

## Buổi 2 — Rẽ nhánh (`if/elif/else`) & Vòng lặp (`for`, `while`)
- **Kiến thức cốt lõi:** So sánh (`== != < <= > >=`), logic (`and`, `or`, `not`), `range(start, stop, step)`, `break`, `continue`.
- **Bài tập tự viết (`day02_loops.py`):**
  1. Viết vòng lặp mô phỏng một "quá trình giảm lỗi": bắt đầu từ `loss = 10.0`, mỗi vòng lặp nhân `loss = loss * 0.7`, dừng lại khi `loss < 0.5` hoặc quá 20 vòng, in ra số bước và giá trị `loss` mỗi bước.
  2. Đếm xem trong các số từ 1 đến 100 có bao nhiêu số chia hết cho 3 hoặc 5.

## Buổi 3 — Hàm (`def`), Tham số & `return`
- **Kiến thức cốt lõi:** Định nghĩa hàm, tham số mặc định (`def train(lr=0.01):`), `return` nhiều giá trị (tuple unpacking), khác biệt giữa `print()` và `return`, type hints cơ bản (`def add(a: float, b: float) -> float:`).
- **Bài tập tự viết (`day03_functions.py`):**
  1. Viết hàm `normalize(x: float, low: float, high: float) -> float` đưa một số về khoảng `[0, 1]`.
  2. Viết hàm `predict_linear(x: float, weight: float, bias: float) -> float` tính `weight * x + bias` (đây chính là phương trình của 1 neuron tuyến tính!).

## Buổi 4 — `list`, `tuple`, `dict`, `set` & List Comprehension
- **Kiến thức cốt lõi:** Tạo/đọc/cắt lát (`slice` như `a[:3]`, `a[-1]`), `enumerate()`, `zip()`, list comprehension (`[x * 2 for x in nums]`), và lưu ý **gán list không tạo bản sao** (`b = a` trỏ chung 1 list, muốn copy phải dùng `list(a)`).
- **Bài tập tự viết (`day04_collections.py`):**
  1. Cho 2 danh sách `weights = [0.2, 0.5, -0.3]` và `inputs = [1.0, 2.0, 3.0]`, dùng `zip()` và vòng lặp (rồi thử lại bằng `sum(...)`) để tính **tích vô hướng (dot product)**: `0.2*1.0 + 0.5*2.0 + (-0.3)*3.0`.
  2. Đếm tần suất xuất hiện của từng từ trong một câu bằng `dict` (bước sơ khai của NLP / Bag-of-Words!).

## Buổi 5 — Đọc/ghi File, CSV, JSON & `try/except`
- **Kiến thức cốt lõi:** `with open(...) as f:`, thư viện chuẩn `json`, `csv`, `pathlib.Path`, bắt lỗi cơ bản bằng `try / except`.
- **Bài tập tự viết (`day05_files_json.py`):**
  1. Lưu một dictionary cấu hình thí nghiệm `{"model": "linear", "lr": 0.01, "epochs": 10}` ra file `config.json`, rồi đọc ngược lại và in ra.
  2. Đọc một file CSV nhỏ (3 cột: `name,hours,score`), tính điểm trung bình và xử lý an toàn nếu thiếu dòng/lỗi số.

## Buổi 6 — `class`, `dataclass` & `if __name__ == "__main__":`
- **Kiến thức cốt lõi:** Lập trình hướng đối tượng mức đủ dùng cho AI (`__init__`, thuộc tính `self.x`, phương thức), `@dataclass` (xuất hiện trong hơn 50% bài học của khóa!), tách file module để `import`.
- **Bài tập tự viết (`day06_classes.py`):**
  1. Tạo `@dataclass class Sample: text: str; label: int`.
  2. Tạo `class CounterModel` có phương thức `fit(samples)` để đếm số lượng từng nhãn và `predict()` trả về nhãn phổ biến nhất (mô hình baseline đầu tiên của bạn!).

## Buổi 7 — Tổng hợp Tuần 1 & Nhập môn NumPy
- **Kiến thức cốt lõi:** Mảng `np.array`, `.shape`, `.dtype`, phép toán vector hóa (`a + b`, `a * 2`, `np.dot(a, b)`, `a.mean()`, `a.std()`), vì sao NumPy nhanh hơn vòng lặp Python thuần.
- **Bài tập tự viết (`day07_numpy_intro.py`):**
  1. Tạo 2 vector ngẫu nhiên gồm 100.000 số, so sánh thời gian tính tích vô hướng giữa vòng lặp Python thuần và `np.dot()` bằng `time.perf_counter()`.
  2. Chuẩn hóa một mảng điểm số `scores` về trung bình `0`, độ lệch chuẩn `1`: `(scores - scores.mean()) / scores.std()`.

---

Sau khi xong Buổi 7, bạn đã hoàn toàn sẵn sàng bước sang **Phase 0 (Bài 01, 10, 02, 06, 05, 13)** và **Phase 1: Math Foundations** trong `ai-engineering-from-scratch`!
