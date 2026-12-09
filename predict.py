import os
import pandas as pd
from sqlalchemy import create_engine

parol = os.environ["DB_PASSWORD"]
url = f"postgresql+psycopg2://postgres:{parol}@host.docker.internal:5432/lab_5"
engine = create_engine(url)

df = pd.read_sql("SELECT * FROM credit_data_clean", engine)
print("Qatorlar soni:", len(df))
print(df.dtypes)