from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
# 데이터베이스에 접속하는 커스텀 모듈
from db import MyDB
# sql 쿼리문이 저장되어 있는 커스텀 모듈
from querys import user

# Flask class 생성
# __name__ :  현재 파일의 이름
app = Flask(__name__)
# MyDB class 생성 -> 지금은 local DB에 접속하기 때문에 생성자 함수 인자를 기본값으로 사용
# 외부에 있는 DATABASE 접근한다면 생성자 함수 인자들을 바꿔줘야 한다.
db = MyDB()
# query문 모듈에서 create_query 실행
db.sql_query(user.create_query)
db.commit()

# 로그인 화면을 보여주는 api 생성
@app.route('/')
def index():
    return render_template('login.html')

@app.route('/signup')
def signup():
    return render_template('signup.html')

# 로그인 api 생성 -> DB server에 등록된 아이디와 비밀번호가 일치하는가?
@app.route('/login', methods=['POST'])
def login():
    # user 모듈 안에 login_query를 이용하여 유저가 입력한 데이터를 확인
    # post 방식으로 유저가 보낸 데이터는 request 안의 form에 데이터가 dict 형태로 존재
    _id = request.form['input_id']
    _pass = request.form['input_pass']
    print("/login[post] input_data : ", _id, _pass)
    # 실제 데이터베이스 서버에 질의를 보내고 결과를 받는다.
    sql_result = db.sql_query(user.login_query, _id, _pass)
    db.commit()
    # _id _pass 따로 보낼 수 있는 이유? 
    # sql_query가 2번째 매개변수가 가변인자를 받아온다 했기 때문에 

    # 로그인이 성공 -> sql_result가 존재한다.
    if sql_result:
        # 로그인이 성공하는 경우 -> dashboard 주소로 이동한다.
        return redirect('/dashboard')
    else:
        # 로그인이 실패하는 경우
        return redirect('/')

# 회원가입 api 생성
@app.route('/signup2', methods=['post'])
def signup2():
    print('/signup2[post] input_data : ', request.form)
    # request.form -> {'input_id' : 'xxx', 'input_pass' : 'xxx', 'input_name' : 'xxx'}
    # dict 형태의 data를 unpacking하여 인자로 사용? -> ** -> input_id = 'xxx', 'input_pass' = 'xxx'
    db.sql_query(user.signup_query, request.form['input_id'], request.form['input_pass'], request.form['input_name'])
    db.commit()
    # 회원가입 완료시 로그인 화면으로 돌아간다.
    return redirect('/')

# dashboard.html 연결하는 api를 생성
@app.route("/dashboard")
def dashboard():
    return render_template('dashboard.html')








# 웹 서버를 실행, 디버그 모드를 ON
app.run(debug=True)