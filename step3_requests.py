import numpy as np
import pandas as pd
from common import OUT, load_events, lay_loi_that

NGUONG = 40   # giờ có score_z >= 40 là giờ bất thường // chưa chắc chắn 

df = load_events()
loi = lay_loi_that(df)
gio = pd.read_csv(OUT / "hour_features.csv", parse_dates=["hour"]).set_index("hour")
gio_xau = gio[gio.score_z >= NGUONG]
print(f"{len(gio_xau)} , {len(gio)}")

cand = loi[loi.hour.isin(gio_xau.index)].copy() #lấy lỗi thật

moi_ip = cand.groupby(["hour", "ip_id"]).agg(n_req=("event_id", "size"),n_tai_khoan=("target_id", "nunique")).reset_index()
cand = cand.merge(moi_ip, on=["hour", "ip_id"])
cand["diem_gio"] = cand.hour.map(gio_xau.score_z)

cand["score"] = np.log1p(cand.n_req) + np.log1p(cand.n_tai_khoan) + 0.1 * np.log1p(cand.diem_gio)
cand[["event_id", "score"]].to_csv(OUT / "suspicious_requests.csv", index=False)
print("Số request đáng ngờ:", len(cand))
