from flask import Flask, render_template, request, redirect, url_for
#  render_template은 다 소문자다 -> 함수겠구나.
# templates라는 폴더 안의 html 문서를 가져오기 위한 기능
# app.py랑 같은 공간에 폴더 만들어
# request 는 유저가 보낸 데이터에 접근하기 위한 기능
# redirect는 특정 주소로 이동할 때 사용
# url_for는 특정 주소를 지정하기 위한 기능(상대 경로 지정 -> app2.py 위치로부터 경로 설정)
from db import MyDB

from querys import user



import pandas as pd




app = Flask(__name__)
db = MyDB()
# 서버가 처음 시작 시 table을 생성한다. 
db.sql_query(user.create_query)
# DB 서버와의 연결을 종료 
db.commit()


# api 목록 식당 메뉴판
# 데코레이션 @
# 네비게이션 - 특정 주소와 함수를 연결
# 주소 - base_url(127.0.0.1:5000) + sub_url(상대 주소) > 이 주소로 요청 들어오면 함수 호출


@app.route("/")
def index():
    # return "Hello Flask"
    # html로 하이퍼링크 생성
    # return "<a href='https://www.google.com'>Google</a>"
    # templates 안의 html 문서 불러와서 되돌려준다 (render_template 이 해줄것)
    return render_template("index2.html")
    # render_template에서는 {{변수명}}는 python 에서의 변수를 담겠다. 
    # {%python code%} code를 인식하여 조건에 맞는 경우에만 html를 추가 
    #                  반복문을 이용해서 html를 반복적으로 추가 


@app.route("/second")
# 함수 이름은 중복 ㄴㄴ
def second():
    return "Second Page"

# login 주소 생성
@app.route('/login')
def login():
    # 유저가 보낸 데이터 받아오기 (flask 프레임워크에서 기능 불러와서 사용)
    # get 방식으로 보낸 데이터 확인
    print(request.args)
    # request.args dict 형태, 각각의 key값으로 data 추출
    print("유저가 입력한 ID : ", request.args['input_id'])
    print("유저가 입력한 password : ", request.args['input_pass'])
    # database server에 해당하는 id pw 모두 일치하는 data 존재하는가?
    if request.args['input_id'] == 'admin' and request.args['input_pass'] == '1234':
        return "로그인 성공"
    else:
        return "ID,PW를 확인해주세요"

# /login2 주소 생성 (post 방식)
# post 방식은 data 숨겨서 보낸다 // 웹브라우저에서 주소창에 입력하여 확인이 불가능
@app.route('/login2', methods=['post'])
def login2():
    # 유저가 보낸 데이터를 확인 
    # post 방식에서는 request.form 에 데이터가 존재 
    print(request.form)
    _id = request.form['input_id']
    _pass = request.form['input_pass']
    # if _id == 'admin' and _pass == '1234':
    #     return render_template("main2.html")
    # else:
    #     # 특정 주소로 이동. 로그인 주소로 이동.
    #     return redirect('/')
    # DB server의 회원 정보를 이용해서 로그인 기능
    # user 모듈 안의 login_query 로드 -> db.sql_query(인자로 사용, data들)
    # login_query에는 2개의 data 필요 (id, password)
    sql_result = db.sql_query(user.login_query, _id, _pass)
    # db서버와연결종료
    db.commit()

    print(sql_result)
    if sql_result:
        # 로그인이 성공했을 때는 특정 데이터를 html과 같이 유저에게 보낸다.
        # 로그인 한 계정 이름을 화면에 표시
        # 로그인 한 계정의 이름은 -> sql_result 안의 ->
        # sql_result : [{'id': 'admin', 'password': '1234', 'name': 'kim'}]
        # 리스트에서 특정 위치 선정 sql_result[0]['name'] -> 'kim'
    
        sql_name = sql_result[0]['name']
        # x_data = ['국어', '영어', '수학', '사회', '과학']
        # y_data = [80, 75, 90, 85, 100]
        df = pd.read_csv("../csv/aapl.csv")
        df2 = df.tail(10)
        # x축의 데이터는 date 컬럼
        x_data = df2['Date'].tolist()
        # y축의 데이터는 Adj close 컬럼 (수정 종가)
        y_data = df2['Adj Close'].tolist()

        th_data = df2.columns.tolist()
        td_data = df2.to_dict('records')

        return render_template('main2.html', 
                               name = sql_name, 
                               x = x_data, 
                               y = y_data,
                               th_data = th_data,
                               td_data = td_data
                               )
    else:
        return redirect('/')

# dashboard.html 파일을 열어주는 api 생성

@app.route('/dashboard2')
def dashboard2():
    return render_template('dashboard2.html')


# host 주소 허용가능 주소목록
# port 방화벽의 문 3306 은 mysql이었나
# debug 버그를 제거한다 
app.run(debug=True)