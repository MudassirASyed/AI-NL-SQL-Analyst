import streamlit as st
from sql_agent import generate_sql, run_sql
from database import insert_customer, insert_product, insert_order

st.title("AI Sales Data Analyst")

tab1, tab2 = st.tabs(["Insert Data", "Ask AI"])

# -----------------------
# INSERT DATA
# -----------------------

with tab1:

    st.header("Add Customer")

    name = st.text_input("Customer Name")
    city = st.text_input("City")

    if st.button("Add Customer"):
        insert_customer(name, city)
        st.success("Customer added")


    st.header("Add Product")

    product_name = st.text_input("Product Name")
    price = st.number_input("Price")

    if st.button("Add Product"):
        insert_product(product_name, price)
        st.success("Product added")


    st.header("Create Order")

    customer_id = st.number_input("Customer ID", step=1)
    product_id = st.number_input("Product ID", step=1)
    quantity = st.number_input("Quantity", step=1)

    if st.button("Create Order"):
        insert_order(customer_id, product_id, quantity)
        st.success("Order created")


# -----------------------
# ASK QUESTIONS
# -----------------------

with tab2:

    st.header("Ask Questions About Your Data")

    question = st.text_input("Ask a question")

    if question:

        sql = generate_sql(question)

        st.subheader("Generated SQL")
        st.code(sql)

        results = run_sql(sql)

        st.subheader("Results")
        st.write(results)