import mysql.connector

def get_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="bala719959",  # 🔹 change this
        database="code_analyzer_db"
    )
    return connection


def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Table for storing user login info
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100) UNIQUE NOT NULL,
            password VARCHAR(100) NOT NULL
        )
    """)

    # Table for storing code analysis history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS code_history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(100),
            input_type VARCHAR(50),
            input_content TEXT,
            output_result TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    cursor.close()
    conn.close()
