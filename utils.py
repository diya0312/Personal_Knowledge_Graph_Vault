from db_connector import get_db_connection

def get_concepts():
    conn = get_db_connection()
    if conn is None:
        return []
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM Concepts;")
    data = cursor.fetchall()
    cursor.close()
    conn.close()
    return data

def add_concept(type, title):
    conn = get_db_connection()
    if conn is None:
        return
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Concepts (type, title, created_on) VALUES (%s, %s, CURDATE())",
        (type, title)
    )
    conn.commit()
    cursor.close()
    conn.close()

