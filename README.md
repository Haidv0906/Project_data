**README**
# Kiểm tra đăng nhập bất thường
Dự án phát hiện bất thường khi đăng nhập từ khâu lọc nhiễu lỗi giả và khám phá dữ liệu theo giờ đến chấm điểm bất thường ở cấp khung giờ và từng request đáng ngờ. Giúp nhận diện sớm các hành vi tấn công.


## Cấu trúc thư mục:
PROJECT/
- ├── data/
- │   └── login_events.csv          # Dữ liệu sự kiện đăng nhập đầu vào
- ├── output/
- │   ├── login.db                  # Cơ sở dữ liệu 
- │   ├── hour_features.csv         # Đặc trưng và điểm bất thường theo giờ
- │   ├── anomalous_hours.csv       # Điểm bất thường của các giờ 
- │   └── suspicious_requests.csv   # Điểm của request đáng ngờ
- └── python/
-     ├── venv/                     # Môi trường ảo 
-     ├── common.py                 # Đọc dữ liệu, chuẩn hóa thời gian và lọc lỗi giả
-     ├── step1_eda.py              # Nạp dữ liệu vào SQLite và thống kê lỗi theo giờ
-     ├── step2_hours.py            # Chấm điểm theo giờ 
-     └── step3_requests.py         # Chấm điểm request đáng ngờ 

## Cách cài đặt và chạy
- pip install pandas numpy
- Chạy common.py  # tạo các đường dẫn và các hàm cần dùng
- Chạy step1_eda.py  # Nạp dữ liệu vào database và truy vấn tổng hợp các lỗi
- Chạy step2_hours.py  # Tạo các đặc trưng của 1 tấn công và chấm điểm bất thường của từng giờ
- Chạy step3_request.py  # Chấm điểm các request đáng ngờ

## Phương pháp
- Lọc lỗi giả: bỏ lỗi `EXPIRED_OTP` xảy ra trong 10 giây sau một lần OTP thành công của cùng thiết bị
- Đặc trưng theo giờ: tổng lỗi, số IP gây lỗi, số lỗi của IP nhiều nhất, số lỗi sai số điện thoại, số tài khoản bị thử
- Điểm giờ: tính trung vị của các đặc trưng theo từng giờ rồi chấm điểm bằng công thức 
- Điểm request: Giờ có điểm >= 40 được coi là bất thường, request có điểm cao hơn nếu IP gửi nhiều request, thử nhiều tài khoản, và giờ đó càng bất thường