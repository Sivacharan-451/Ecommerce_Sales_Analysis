
import pandas as pd
import streamlit as st

from db_connection import get_db_engine


@st.cache_data(ttl=300)
def load_sales_data():
    """
    Load e-commerce sales data from MySQL
    into a Pandas DataFrame.
    """

    engine = get_db_engine()

    query = """
        SELECT *
        FROM ecommerce_sales
    """

    with engine.connect() as connection:
        df = pd.read_sql(query, connection)

    return df
