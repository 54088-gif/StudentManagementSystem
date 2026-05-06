from flask import Flask, render_template, request, redirect
import pyodbc

app = Flask(__name__)

# 请替换为你自己的 SQL Server 连接信息
SQL_SERVER = "(local)"  # 你的服务器名
SQL_DATABASE = "StudentDB"
# -------------------------------------------------------------------------

# 安全连接数据库（加异常处理，方便排错）
try:
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        f"SERVER={SQL_SERVER};"
        f"DATABASE={SQL_DATABASE};"
        "Trusted_Connection=yes;"
    )
    print("✅ 数据库连接成功！")
except Exception as e:
    print(f"❌ 数据库连接失败：{e}")
    print("请检查：1. SQL Server 是否运行 2. 连接配置是否正确 3. ODBC Driver 17 是否安装")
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
