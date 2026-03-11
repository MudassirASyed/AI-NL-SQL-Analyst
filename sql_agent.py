import sqlite3
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def generate_sql(question):

    schema = """
    Database schema:

    customers(id, name, city)

    products(id, name, price)

    orders(id, customer_id, order_date)

    order_items(id, order_id, product_id, quantity)
    """

    prompt = f"""
    You are a data analyst.

    Convert the user's question into a SQL query.

    Only return the SQL query.

    {schema}

    Question: {question}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    sql_query = response.choices[0].message.content.strip()
    sql_query = sql_query.replace("```sql", "")
    sql_query = sql_query.replace("```", "")
    sql_query = sql_query.strip()



    return sql_query


def run_sql(sql_query):

    conn = sqlite3.connect("data/sales.db")
    cursor = conn.cursor()

    cursor.execute(sql_query)

    results = cursor.fetchall()

    conn.close()

    return results