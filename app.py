import streamlit as st
import requests

st.set_page_config(page_title="QueryForge", page_icon="🚀")
st.title("🚀 QueryForge: Text-to-SQL AI")
st.markdown("Ask a question in English, and our AI will write the SQL and fetch the data.")

question = st.text_input("Ask a question about your data:", "How many customers are from the USA?")

if st.button("Generate & Run SQL"):
    if question:
        with st.spinner("Thinking..."):
            try:
                response = requests.post("http://127.0.0.1:8000/query", json={"question": question})
                data = response.json()
                
                st.subheader("Generated SQL:")
                st.code(data["sql"], language="sql")
                
                st.subheader("Database Result:")
                if data["error"]:
                    st.error(f"Error executing SQL: {data['error']}")
                else:
                    st.write(data["result"])
            except Exception as e:
                st.error(f"Make sure the FastAPI server is running! Error: {e}")
