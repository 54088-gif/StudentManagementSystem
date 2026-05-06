from flask import Flask, render_template, request, redirect
import pyodbc

app = Flask(__name__)

# 连接你的 SQL Server（已适配你的环境）
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(local);"
    "DATABASE=StudentDB;"
    "Trusted_Connection=yes;"
)

# 首页：显示所有学生
@app.route('/')
def index():
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Students")
    students = cursor.fetchall()
    return render_template('index.html', students=students)

# 添加学生
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    major = request.form['major']

    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO Students (name, age, gender, major) VALUES (?, ?, ?, ?)",
        name, age, gender, major
    )
    conn.commit()
    return redirect('/')

# 删除学生
@app.route('/delete/<int:id>')
def delete(id):
    cursor = conn.cursor()
    cursor.execute("DELETE FROM Students WHERE id=?", id)
    conn.commit()
    return redirect('/')

# 跳转到修改页面（回显原有数据）
@app.route('/edit/<int:id>')
def edit(id):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Students WHERE id=?", id)
    student = cursor.fetchone()  # 获取单条学生数据
    return render_template('edit.html', student=student)

# 提交修改（更新数据库）
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    age = request.form['age']
    gender = request.form['gender']
    major = request.form['major']

    cursor = conn.cursor()
    cursor.execute(
        "UPDATE Students SET name=?, age=?, gender=?, major=? WHERE id=?",
        name, age, gender, major, id
    )
    conn.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)