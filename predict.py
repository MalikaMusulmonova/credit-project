import os
import pandas as pd
from sqlalchemy import create_engine
from sklearn.linear_model import LinearRegression

parol = os.environ["DB_PASSWORD"]
url = f"postgresql+psycopg2://postgres:{parol}@host.docker.internal:5432/lab_5"
engine = create_engine(url)

# 1. Ma'lumotni o'qish
df = pd.read_sql("SELECT * FROM credit_data_clean", engine)
print("Qatorlar soni:", len(df))

# 2. Matnni son va sanaga aylantirish
df["summa"] = pd.to_numeric(df["contract_amount_equivalent"].str.replace(" ", "").str.replace(",", "."), errors="coerce")
df["sana"] = pd.to_datetime(df["issue_date"], errors="coerce", dayfirst=True)
df["oy"] = df["sana"].dt.to_period("M").dt.to_timestamp()
df = df.dropna(subset=["summa", "oy", "district_clean"])

# 3. Tuman va oy bo'yicha jami summa
oylik = df.groupby(["district_clean", "oy"])["summa"].sum().reset_index()

# 4. Har bir tuman uchun keyingi oyni bashorat qilish
natijalar = []
for tuman, guruh in oylik.groupby("district_clean"):
    guruh = guruh.sort_values("oy")
    if len(guruh) < 3:
        continue
    X = [[i] for i in range(len(guruh))]
    y = guruh["summa"].values
    model = LinearRegression().fit(X, y)
    bashorat = model.predict([[len(guruh)]])[0]
    keyingi_oy = guruh["oy"].max() + pd.DateOffset(months=1)
    natijalar.append({"district": tuman, "oy": keyingi_oy, "bashorat_summa": max(bashorat, 0)})

natija = pd.DataFrame(natijalar)
natija["yaratilgan_vaqt"] = pd.Timestamp.now()

# 5. Postgres'ga yozish
natija.to_sql("credit_forecast", engine, if_exists="replace", index=False)
print("Bashorat yozildi:", len(natija), "ta tuman")