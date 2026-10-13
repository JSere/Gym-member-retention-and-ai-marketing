import pandas as pd
from sqlalchemy import create_engine

# Load cleaned CSV file
file_path = "data/processed/gym_members_cleaned.csv"
df = pd.read_csv(file_path)
print(f"Data loaded from CSV: {len(df)} rows found.")

# connection  database 'crossfit_retention_db'
db_user = "postgres"
db_password = "123456" 
db_host = "localhost"
db_port = "5432"
db_name = "crossfit_retention_db"

connection_string = f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
engine = create_engine(connection_string)

# Load data new table named 'gym_members' (replaces if it exists)
try:
    df.to_sql("gym_members", con=engine, if_exists="replace", index=False)
    print("Data successfully loaded into the PostgreSQL table 'gym_members'!")
except Exception as e:
    print(f"An error occurred while loading data: {e}")