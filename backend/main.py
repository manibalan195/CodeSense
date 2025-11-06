from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import get_connection, create_tables
from models import User
from ai_routes import router as ai_router

# ✅ Initialize FastAPI
app = FastAPI(title="AI Code Analyzer Backend")

# ✅ Allow frontend access (CORS)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # You can restrict this later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ Include AI routes
app.include_router(ai_router)

# ✅ Create database tables if not exist
create_tables()


# ==============================
# 🔹 User Signup Endpoint
# ==============================
@app.post("/signup")
def signup(user: User):
    conn = get_connection()
    cursor = conn.cursor()

    # Check if username already exists
    cursor.execute("SELECT * FROM users WHERE username = %s", (user.username,))
    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        raise HTTPException(status_code=400, detail="Username already exists")

    # Insert new user
    cursor.execute(
        "INSERT INTO users (username, password) VALUES (%s, %s)",
        (user.username, user.password)
    )
    conn.commit()
    conn.close()
    return {"message": "✅ User registered successfully!"}


# ==============================
# 🔹 User Login Endpoint
# ==============================
@app.post("/login")
def login(user: User):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE username = %s AND password = %s",
        (user.username, user.password)
    )
    result = cursor.fetchone()
    conn.close()

    if result:
        return {"message": "✅ Login successful!", "username": user.username}
    else:
        raise HTTPException(status_code=401, detail="Invalid username or password")
