r"""Buổi 1 — Làm quen Python cho AI Engineering.

Chạy file này bằng lệnh:
    python d:\AI_Engineer\my-practice\00-python-basics\day01_hello_ai.py
"""

# 1. Biến và các kiểu dữ liệu cơ bản
learner_name: str = "AI Engineer tương lai"
hours_per_day: float = 3
days_per_week: int = 7
is_beginner: bool = True

weekly_hours = hours_per_day * days_per_week
print(f"Xin chào, {learner_name}!")
print(f"Nhịp học mục tiêu: {weekly_hours:.1f} giờ/tuần (mới bắt đầu: {is_beginner})")

# 2. Một phép tính "AI" thu nhỏ đầu tiên: một neuron tuyến tính (y = w * x + b)
# Giả sử dự đoán điểm thi (y) từ số giờ ôn bài (x)
study_hours = 4.0
weight = 1.8
bias = 2.0

predicted_score = weight * study_hours + bias
print(f"\nVới {study_hours} giờ ôn bài -> dự đoán điểm = {predicted_score:.2f}")

# 3. Thử thách nhỏ cho bạn:
# Hãy sửa giá trị của study_hours, weight, bias ở trên rồi chạy lại file.
# Sau đó, thử viết thêm 3 biến điểm toán, lý, anh và in ra điểm trung bình (làm tròn 2 chữ số).

#DapAn0: 7/2=3.5, 7//2=3, 7%2=1,predicted_score = 9.2.
Toan=8.58
Anh=7.79
Ly=9.36
trungbinh=(Toan+Anh+Ly)/3
print(f"\nĐiểm các môn lần lượt là:\n-Anh:{Anh}\n-Toán:{Toan}\n-Lý:{Ly}\nĐiểm trung bình = {trungbinh:.2f}")

