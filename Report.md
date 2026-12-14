# Kiểm tra đăng nhập bất thường

Dự án phát hiện bất thường khi đăng nhập từ lọc nhiễu lỗi giả và khám phá dữ liệu theo giờ đến chấm điểm bất thường 
ở các khung giờ và từng request đáng ngờ. Giúp nhận diện sớm các hành vi tấn công.
# Cách làm 

- B1: Tạo một file đường dẫn và tạo 2 hàm dùng load dữ liệu từ file csv, loại bỏ lỗi giả bằng cách
bỏ lỗi `EXPIRED_OTP` xảy ra trong 10 giây sau một lần OTP thành công của cùng thiết bị

- B2: Tạo một file db sau đó nạp dữ liệu đầu vào vào db để truy vấn
tạo một bảng có dạng.
| Cột | Ý nghĩa |
|---|---|
|tong_event||tổng các sự kiện theo giờ|
|gio||các giờ về dạng Việt Nam|
|tong||tổng lỗi theo gio|
|so_ip_loi||số lỗi ip theo gio|
|so_dt||số lỗi sai số điện thoại|
|sai_mat_khau||số lỗi sai mật khẩu|
|gio_trong_ngay||24 giwof trong ngày|

- tính trung vị các lỗi theo 24 giờ trong ngày
- B3: Tạo các đặc trưng: tổng lỗi, số IP gây lỗi, số lỗi của IP nhiều nhất, số lỗi sai số điện thoại, số tài khoản bị thử.
tính trung vị của mỗi đặc trưng theo từng giờ trong ngày để xác định các giờ bất thường.
tính điểm các giờ theo công thức z = (h[col] - median) / (1.4826 * m) sau đó lấy lớn nhất

- B4: chọn ngưỡng là 40. Sử dụng file hours_feature.cvs sắp xếp lại côt score_z ta thấy điểm phân bố nhỏ 
nhất của nhóm cao là 200, cao nhất của nhóm thấp là 37 nên chọn ngưỡng là 40 để khi có giờ có điểm vượt quá 40 thì đó là giờ đáng ngờ.
lấy lỗi thật trong những giờ bất thường thành tập cand: các tập request đc chấm điểm.
Đo hành vi của ip : ip gây bao lỗi(n_req), ip truy cập bao tk(n_tai_khoan).
tính điểm request: cand["score"] = np.log1p(cand.n_req) + np.log1p(cand.n_tai_khoan) + 0.1 * np.log1p(cand.diem_gio):
|Tham số||Ý nghĩa|
|---||---|
|np.log1p(n_req)||ip gửi nhiều request|
|np.log1p(n_tai_khoan)||ip gửi nhiều tài khoản|
|np.log1p(diem_gio)||thêm điểm của giờ|
- những request có điểm cao là những request đáng ngờ.

# Điểm chưa chắc chắn:

- ngưỡng là 40 chưa chắc chắn vì chọn dựa vào phân bố điểm giờ
- Hệ số 0.1 vì chọn để điểm giờ khi cộng vào điểm request không bị quá cao 

# Hướng làm tiếp 
- xây dựng biểu đồ tìm lỗi theo thời gian
- Dùng mô hình Isolation Forest để chấm điểm các giờ để đối chiếu với kết quả -> tăng độ tin cậy
- xây dựng mô hình phân loại các lỗi : dò mật khẩu, dò sđt, dò otp...






