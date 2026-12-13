import pandas as pd
from common import OUT, load_events, lay_loi_that

df = load_events() #toàn bộ dữ liệu
loi = lay_loi_that(df) #tập đã bỏ lỗi giả

h = pd.DataFrame(index=pd.date_range(df.hour.min(), df.hour.max(), freq="h"))
h.index.name = "hour" 
h["so_loi"] = loi.groupby("hour").size()          #tổng đăng nhập lỗi trong giờ //  mỗi giờ có 2-5 lỗi mà 1 giờ có 1000 lỗi thì là tấn công                           
h["so_ip"] = loi.groupby("hour").ip_id.nunique()      # số IP gửi request lỗi trong giờ   //                       
h["ip_nhieu_nhat"] = loi.groupby(["hour", "ip_id"]).size().groupby("hour").max()  #phát hiện ip gửi nhiều request lỗi nhất trong giờ // xác định ip đang tấn công
h["sai_sodt"] = loi[loi.error_code == "NOT_FOUND_NUMBER"].groupby("hour").size()    #sđt không tồn tại trong giờ // xác định tấn công dò số
h["so_tai_khoan"] = loi[loi.target_id != ""].groupby("hour").target_id.nunique()  # số tài khoản bị thử trong giờ // xác định tấn công dò mật khẩu
h = h.fillna(0)
h["gio_trong_ngay"] = h.index.hour
col = ["so_loi", "so_ip", "ip_nhieu_nhat", "sai_sodt", "so_tai_khoan"]

# so mỗi giờ với các giờ trong ngày 
median = h.groupby("gio_trong_ngay")[col].transform("median") #> lấy mốc hành vi thông thường của từng giờ trong ngày
m = (h[col] - median).abs().groupby(h["gio_trong_ngay"]).transform("median").replace(0, 1)
z = (h[col] - median) / (1.4826 * m) # Hệ số hiệu chỉnh MAD
h["score_z"] = z.abs().max(axis=1) # tính theo chiều ngang      # đặc trưng nào lệch nhiều nhất thì lấy


h.reset_index().rename(columns={"hour": "hour_utc", "score_z": "score"})[["hour_utc", "score"]] \
    .to_csv(OUT / "anomalous_hours.csv", index=False)
h.to_csv(OUT / "hour_features.csv")
