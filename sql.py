from fastapi import FastAPI # type: ignore
from pydantic import BaseModel # type: ignore
from groq import Groq # type: ignore
import os
from dotenv import load_dotenv # type: ignore

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="SQL Query Generator with Groq", version="1.0")

# Initialize Groq client
groq_api_key = os.getenv("GROQ_API_KEY")
client = Groq(api_key=groq_api_key)

# Pydantic model for user input
class Query(BaseModel):
    question: str

# Endpoint to generate SQL queries
@app.post("/generate_sql/")
async def generate_sql(query: Query):
    """
    Receives a natural language question and returns a generated SQL query using Groq's LLM.
    """
    prompt = f"Convert the following natural language request into a SQL query:\n{query.question}"

    try:
        response = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama3-8b-8192"
        )
        sql_query = response.choices[0].message.content.strip()
        return {"sql": sql_query}
    except Exception as e:
        return {"error": str(e)}
