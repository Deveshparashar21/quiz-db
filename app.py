from flask import Flask, render_template, request,jsonify
from database import getConnection
from models import create_tables

app = Flask(__name__)
create_tables()

@app.route('/')
def home():
    return render_template('index.html')
#CREATE QUESTION
@app.route('/add_questions',methods=['POST'])
def add_question():
    data=request.form
    conn=getConnection()
    cursor=conn.cursor()

    cursor.execute("""
    INSERT INTO questions (question, option1, option2, option3, option4, correct_answer)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (
        data['question'],
        data['option1'],
        data['option2'],
        data['option3'],
        data['option4'],
        data['correct_answer']
    ))

    conn.commit()
    conn.close()

    return "Question Added Successfully!"

@app.route('/get_questions', methods=['GET'])
def get_questions():
    conn = getConnection()
    cursor = conn.cursor()

    questions = cursor.execute("SELECT * FROM questions").fetchall()
    conn.close()

    return jsonify([dict(q) for q in questions])

@app.route('/questions')
def show_questions():
    conn = getConnection()
    cursor = conn.cursor()
    questions = cursor.execute("SELECT * FROM questions").fetchall()
    conn.close()

    return render_template("questions.html", questions=questions)

@app.route('/quiz')
def quiz():
    conn = getConnection()
    cursor = conn.cursor()
    questions = cursor.execute("SELECT * FROM questions").fetchall()
    conn.close()

    return render_template("quiz.html", questions=questions)
@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    user_answers = request.form
    conn = getConnection()
    cursor = conn.cursor()

    score = 0
    total = 0

    for q_id, user_answer in user_answers.items():
        correct = cursor.execute(
            "SELECT correct_answer FROM questions WHERE id=?",
            (q_id,)
        ).fetchone()
        if correct:
            total += 1
            if correct['correct_answer'] == user_answer:
                score += 1

    conn.close()
    return f"Your Score: {score}/{total}"

if __name__ == '__main__':
    app.run(debug=True)



