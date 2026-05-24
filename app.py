from flask import Flask, render_template, jsonify
import sqlite3

app = Flask(__name__)

def get_students():
    conn = sqlite3.connect('students.db')
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM students")
    rows = cursor.fetchall()
    conn.close()
    students = []
    for row in rows:
        students.append(row[0])
    return students
@app.route("/")
def home():
    return render_template('index.html')

@app.route("/get-name")
def get_name():
    students = get_students()
    return jsonify(students)

if __name__ == "__main__":
    app.run(debug=True)
