import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "data/login_events.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)


def load_events():
    df = pd.read_csv(DATA,sep=";",keep_default_na=False)
    df["ts"] = pd.to_datetime(df["ts_utc"]).dt.tz_localize(None)
    df["hour"] = df["ts"].dt.floor("h") 
    return df


def lay_loi_that(df):
    
    ok = df[(df.event_type == "phone_otp") & (df.result == "success") & (df.device_id != "")]
    ok = ok[["device_id", "ts"]].rename(columns={"ts": "ts_ok"}).sort_values("ts_ok")

    exp = df[(df.error_code == "EXPIRED_OTP") & (df.device_id != "")].sort_values("ts")
    ghep = pd.merge_asof(exp, ok, left_on="ts", right_on="ts_ok", by="device_id",tolerance=pd.Timedelta(seconds=10))
    fake = set(ghep[ghep.ts_ok.notna()].event_id)
    print(len(fake))

    return df[(df.result == "fail") & (~df.event_id.isin(fake))]
