from database import getConnection
def create_tables():
    conn=getConnection()
    cursor=conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS questions (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT,
        option1 TEXT,
        option2 TEXT,
        option3 TEXT,
        option4 TEXT,
        correct_answer TEXT
    )           
    """)
    #cursor.execute("DELETE FROM questions") 

    print("Deleted")
    conn.commit()
    conn.close()