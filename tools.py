import psycopg
import pandas as pd
from sqlalchemy import create_engine
from langchain.tools import tool

#postgresql+psycopg://USERNAME:PASSWORD@HOST:PORT/DATABASE

engine = create_engine(
    "postgresql+psycopg://postgres@localhost:5432/retail"
)

@tool
def execute_query(query):
    """
    use this tool to run a select query and get the result
    """
    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df

@tool
def get_schema():
    """
    use this tool to get the schema of all the tables from the database
    """
    query = f"""
    SELECT
    cols.table_name,
    cols.column_name,
    cols.data_type
    FROM information_schema.columns cols
    WHERE cols.table_schema = 'public'
    ORDER BY cols.table_name;
"""

    with engine.connect() as conn:
        df = pd.read_sql(query, conn)

    return df.to_string(index=False)

print(get_schema())
