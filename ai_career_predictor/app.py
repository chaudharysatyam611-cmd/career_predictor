from flask import Flask,render_template,request,redirect,url_for
from ai_engine import generate_questions,check_answers
from career_engine import predict_career
from database import create_db,save_student,update_result

app=Flask(__name__)

create_db()

questions_store={}

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/register",methods=["GET","POST"])
def register():

    if request.method=="POST":

        sid=request.form["student_id"]
        level=request.form["level"]

        save_student(sid,level)

        questions=generate_questions(level,sid)

        questions_store[sid]=questions

        return redirect(url_for("quiz",sid=sid))

    return render_template("register.html")


@app.route("/quiz/<sid>",methods=["GET","POST"])
def quiz(sid):

    questions=questions_store.get(sid,[])

    if request.method=="POST":

        answers=request.form.to_dict()

        score,analysis=check_answers(questions,answers)

        career,details=predict_career(score)

        update_result(sid,score,career)

        leaderboard = get_leaderboard()

        return render_template(
            "result.html",
             score=score,
             career=career,
             details=details,
             leaderboard=leaderboard )

        

    return render_template("quiz.html",questions=questions)
import sqlite3

def get_leaderboard():

    conn = sqlite3.connect("students.db")

    cur = conn.cursor()

    cur.execute("SELECT student_id, score FROM students ORDER BY score DESC LIMIT 5")

    data = cur.fetchall()

    conn.close()

    return data


if __name__=="__main__":
    app.run(debug=True)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)    
