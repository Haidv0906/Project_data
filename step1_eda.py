import sqlite3
import pandas as pd
from common import BASE, DATA

con = sqlite3.connect(BASE / "output/login.db")
con.execute("DROP TABLE IF EXISTS events")

for chunk in pd.read_csv(DATA,sep = ";", chunksize=200_000, keep_default_na=False, on_bad_lines="warn"):
    chunk.to_sql("events", con, if_exists="append", index=False)
con.execute("CREATE INDEX ix_ts ON events(ts_utc)")
con.execute("CREATE INDEX ix_ip ON events(ip_id)")
con.commit()

hourly = pd.read_sql("""
    SELECT strftime('%Y-%m-%d %H:00', ts_utc) AS gio,
           COUNT(*)                                                 AS tong_event,
           SUM(result = 'fail')                                     AS so_loi,
           COUNT(DISTINCT CASE WHEN result = 'fail' THEN ip_id END) AS so_ip_loi,
           SUM(error_code = 'NOT_FOUND_NUMBER')                     AS sai_sodt,
           SUM(error_code = 'PASSWORD_INCORRECT')                   AS sai_mat_khau
    FROM events GROUP BY gio ORDER BY gio
""", con)
hourly["gio_trong_ngay"] = pd.to_datetime(hourly["gio"]).dt.hour

#Trung vị số lỗi theo giờ trong ngày (UTC)
print(hourly.groupby("gio_trong_ngay")["so_loi"].median())

#15 giờ nhiều lỗi nhất
print(hourly.sort_values("so_loi", ascending=False).head(15).to_string(index=False))
