import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from fastapi import FastAPI
from pydantic import BaseModel
from src.db import get_engine
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from sqlalchemy import text
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(title="QueryForge API")

llm = ChatGroq(
    temperature=0, 
    model_name="openai/gpt-oss-120b",
    groq_api_key=os.getenv("GROQ_API_KEY")
)

class QueryRequest(BaseModel):
    question: str

def get_schema():
    engine = get_engine()
    schema_info = ""
    with engine.connect() as conn:
        tables = [r[0] for r in conn.execute(text("SHOW TABLES"))]
        for table in tables:
            schema_info += f"Table: {table}\n"
            columns = conn.execute(text(f"DESCRIBE {table}"))
            for col in columns:
                schema_info += f"  - {col[0]} ({col[1]})\n"
    return schema_info

@app.post("/query")
def ask_question(req: QueryRequest):
    try:
        schema = get_schema()
        prompt = PromptTemplate.from_template("""
        You are an expert MySQL developer. Based on the schema below, write a SQL query to answer the user's question.
        Only return the raw SQL query, nothing else. No markdown formatting, no explanations.

        Schema:
        {schema}
        Question: {question}
        SQL Query: 
        """)
        
        chain = prompt | llm
        sql = chain.invoke({"schema": schema, "question": req.question}).content.strip()
        
        sql = sql.replace("```sql", "").replace("```", "").strip()
        
        engine = get_engine()
        with engine.connect() as conn:
            result = conn.execute(text(sql))
            rows = [list(row) for row in result]
        return {"sql": sql, "result": rows, "error": None}
    except Exception as e:
        return {"sql": "Error generating SQL", "result": None, "error": str(e)}
