import os
import google.generativeai as genai
from fastapi import APIRouter, Query
from dotenv import load_dotenv
from database import get_connection

# Load environment variables (for GEMINI API key)
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

router = APIRouter()


# ==============================
# 🔹 AI Code Analysis Endpoint
# ==============================
@router.post("/analyze_code")
async def analyze_code(
    prompt: str = Query(..., description="Your code or question"),
    username: str = Query("guest"),
    input_type: str = Query("General")
):
    try:
        model = genai.GenerativeModel("models/gemini-2.5-flash")
        response = model.generate_content(prompt)
        result_text = response.text

        # ✅ Save result to MySQL
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO code_history (username, input_type, input_content, output_result)
            VALUES (%s, %s, %s, %s)
        """, (username, input_type, prompt, result_text))
        conn.commit()
        conn.close()

        return {"response": result_text}
    except Exception as e:
        return {"error": str(e)}


# ==============================
# 🔹 Retrieve User Analysis History
# ==============================
@router.get("/get_history")
async def get_history(username: str = "guest"):
    try:
        conn = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("""
            SELECT id, username, input_type, input_content, output_result, created_at
            FROM code_history
            WHERE username = %s
            ORDER BY created_at DESC
        """, (username,))

        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        if not rows:
            return {"history": []}

        return {"history": rows}

    except Exception as e:
        return {"error": str(e)}


@router.delete("/delete_history/{record_id}")
async def delete_history(record_id: int):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM code_history WHERE id = %s", (record_id,))
        conn.commit()
        cursor.close()
        conn.close()

        # Return a clear confirmation message
        return {"message": f"Record {record_id} deleted successfully."}
    except Exception as e:
        return {"error": str(e)}