from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Kowshik@123",
        database="todo_db"
    )

@app.route('/')
def index():
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("SELECT * FROM todos")
    tasks = cursor.fetchall()
    cursor.close()
    db.close()
    return render_template("index.html", tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task = request.form["task"]
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("INSERT INTO todos (task) VALUES (%s)", (task,))
    db.commit()
    cursor.close()
    db.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    db = get_db_connection()
    cursor = db.cursor()
    cursor.execute("DELETE FROM todos WHERE id=%s", (id,))
    db.commit()
    cursor.close()
    db.close()
    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)
