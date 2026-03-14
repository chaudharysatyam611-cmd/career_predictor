import sqlite3

def create_db():

    conn=sqlite3.connect("students.db")

    cur=conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
    student_id TEXT,
    level TEXT,
    score INTEGER,
    career TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_student(sid,level):

    conn=sqlite3.connect("students.db")

    cur=conn.cursor()

    cur.execute(
    "INSERT INTO students VALUES(?,?,?,?)",
    (sid,level,0,"pending"))

    conn.commit()
    conn.close()


def update_result(sid,score,career):

    conn=sqlite3.connect("students.db")

    cur=conn.cursor()

    cur.execute(
    "UPDATE students SET score=?,career=? WHERE student_id=?",
    (score,career,sid))

    conn.commit()
    conn.close()