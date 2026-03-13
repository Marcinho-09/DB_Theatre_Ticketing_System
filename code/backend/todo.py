# import caching as caching
import math
from time import strftime

from flask import Flask, jsonify, request
from sqlalchemy import text

from config import BaseConfig
from flask_sqlalchemy import SQLAlchemy
import auth
# from aliyunsms.sms_send import send_sms
import json
import random
import datetime
from redis import StrictRedis

from datetime import timedelta
from datetime import datetime
import random

# 创建redis对象
redis_store = StrictRedis(host=BaseConfig.REDIS_HOST, port=BaseConfig.REDIS_PORT, decode_responses=True)

# 跨域
from flask_cors import CORS
from flask_cors import cross_origin

app = Flask(__name__)

# 添加配置数据库
app.config.from_object(BaseConfig)
# 初始化拓展,app到数据库的ORM映射
db = SQLAlchemy(app)

# 检查数据库连接是否成功
with app.app_context():
    with db.engine.connect() as conn:
        rs = conn.execute(text("select 1"))
        print(rs.fetchone())


# 用户登录
@app.route("/api/user/login", methods=["POST"])
@cross_origin()
def user_login():
    print(request.json)
    phone_num = request.json.get("userortel").strip()
    password = request.json.get("password").strip()
    account_type = request.json.get("account_type").strip()
    if account_type == "管理":
        account_t = 0
    else:
        account_t = 1
    sql = ('select * ' \
           + 'from accounts ' \
           + 'where phone_number = "{0}" and password = "{1}" and account_type = "{2}"').format(phone_num, password, account_t)
    data = db.session.execute(text(sql)).first()
    print(data)
    if data != None:
        user = {'account_id': data[0], 'account_name': data[1], 'phone_number': data[2], 'password': data[5]}
        # 生成token
        token = auth.encode_func(user)
        print(token)
        return jsonify({"code": 200, "msg": "登录成功", "token": token, "role": data[4]})
    else:
        return jsonify({"code": 1000, "msg": "用户名或密码错误"})


# 用户注册__发送验证码
# @app.route("/api/user/register/send_sms", methods=["POST"])
# @cross_origin()
# def register_sms():
#     # print(request.json)
#     phone = request.json.get("telephone")
#     # print(str(phone))
#     # params = {'code': '756821'}  # abcd就是发发送的验证码，code就是模板中定义的变量
#     # print(params)
#     # 生成随机的6位验证码
#     num = random.randrange(100000, 999999)
#     params = {'code': 123456}
#     params['code'] = num
#
#     # 将验证码保存到redis中，第一个参数是key，第二个参数是value，第三个参数表示60秒后过期
#     redis_store.set('valid_code:{}'.format(phone), num, 600)
#     print(redis_store.get('valid_code:{}'.format(phone)))
#     # 调用send_sms函数来发送短信验证码
#     result = send_sms(str(phone), json.dumps(params))
#     print(result)
#     if result[3]:
#         return jsonify({"code": "200", "msg": "验证码发送成功"})
#     else:
#         return jsonify({"code": '1000', "msg": "验证码发送失败"})


# # 用户注册__检测验证码和手机是否在数据库中
# @app.route("/api/user/findback", methods=["POST"])
# @cross_origin()
# def findback():
#     rq = request.json
#     # 获取验证码和手机号
#     password = rq.get("password")
#     vercode = rq.get("vercode")
#     telephone = rq.get("telephone")
#
#     if vercode != redis_store.get('valid_code:{}'.format(telephone)):
#         return jsonify({"status": "1000", "msg": "验证码错误"})


#用户注册__检测验证码和手机是否在数据库中
@app.route("/api/user/register/test", methods=["POST"])
@cross_origin()
def register_test():
    print(1)
    rq = request.json
    # 获取验证码和手机号
    username = rq.get("username")
    password = rq.get("password")
    telephone = rq.get("telephone")
    code = rq.get("code")

    # # 先判断验证码对错
    # if vercode != redis_store.get('valid_code:{}'.format(telephone)):
    #     return jsonify({"status": "1000", "msg": "验证码错误"})

    data = db.session.execute(text('select * from accounts where phone_number="%s"' % telephone)).fetchall()
    if not data:
        if code == "0423":

            db.session.execute(text('insert into accounts(account_name,password,phone_number,account_level,account_type) '
                                    'value("%s","%s","%s",0,0)' % (username, password, telephone)))
            db.session.commit()
            return jsonify({"status": "200", "msg": "管理员注册成功"})
        else:
            db.session.execute(
                text('insert into accounts(account_name,password,phone_number,account_level,account_type) '
                     'value("%s","%s","%s",0,1)' % (username, password, telephone)))
            db.session.commit()
            return jsonify({"status": "200", "msg": "用户注册成功"})
    else:
        return jsonify({"status": "1000", "msg": "该用户已存在"})


def get_token_id(token):
    data = auth.decode_func(token)
    id = data['account_id']
    return (id)


# user mode
# 用户界面获取店铺信息
@app.route("/api/user/shop", methods=["GET"])
@cross_origin()
def user_get_shop():
    data = db.session.execute(text('select * from play')).fetchall()

    Data = []
    for i in range(len(data)):
        play_id = data[i][0]
        introduction = data[i][7]
        duration = data[i][8]
        data2 = db.session.execute(text('select venue_id,start_time from schedule where play_id=%d' % play_id)).fetchall()
        venue_id = data2[0][0]
        data3 = db.session.execute(text('select size from venue where venue_id=%d' % venue_id)).fetchall()
        venue_size = data3[0][0]
        data4 = db.session.execute(text('select ticket_comment from ticket where play_id=%d' % play_id)).fetchall()
        comments = []
        print(data4)
        if len(data4) != 0:
            for comment in data4:
                comments.append(comment[0])
        print(comments)
        data_price = db.session.execute(
            text('select seat_section,seat_price,seat_row,seat_seat from seat where venue_id=%d' % int(venue_id))).fetchall()
        seat_section = data_price[0][0]
        priceOptions = []
        rowOptions = []
        seatOptions = []
        for tuple in data_price:
            temp1 = {
                'label': tuple[1],
                'value': tuple[1],
                'section': tuple[0]
            }
            priceOptions.append(temp1)
            temp2 = {
                'label': tuple[2],
                'value': tuple[2],
                'price': tuple[1],
            }
            rowOptions.append(temp2)
            temp3 = {
                'label': tuple[3],
                'value': tuple[3],
                'price': tuple[1]
            }
            seatOptions.append(temp3)
        start_time = data2[0][1]
        total_start_seconds = start_time.total_seconds()
        hours = int(total_start_seconds // 3600)
        minutes = int((total_start_seconds % 3600) // 60)
        seconds = int(total_start_seconds % 60)

        # 格式化为字符串
        formatted_start_time = f"{hours:02}:{minutes:02}:{seconds:02}"
        dic = dict(play_id=data[i][0], title=data[i][1], poster=data[i][2], language=data[i][3], start_time=formatted_start_time,
                   play_type=data[i][4], start_d=data[i][5], end_d=data[i][6], venue_size=venue_size, introduction=introduction,
                   duration=duration, priceOptions=priceOptions, rowOptions=rowOptions, seatOptions=seatOptions,
                   seat_section=seat_section, venue_id=venue_id, comments=comments)
        Data.append(dic)

    # return jsonify({"status":"200", "tabledata": Data})
    return jsonify(status=200, tabledata=Data)

@app.route("/api/user/seats", methods=["GET"])
@cross_origin()
def user_get_seats():
    play_date = request.args.get("play_date")
    ticket_price = request.args.get("ticket_price", type=int)
    venue_id = request.args.get("venue_id", type=int)
    print(play_date)
    print(ticket_price)
    print(venue_id)
    data_sec = db.session.execute(text('select seat_section from seat where venue_id=%d and seat_price=%d'
                                       %(venue_id, ticket_price))).fetchall()
    data_seats = db.session.execute(text('select ticket_row,ticket_seat from ticket where ticket_date="%s" and price=%d'
                                         %(play_date, ticket_price))).fetchall()
    print(data_sec)
    print(data_seats)
    occupiedSeats = []
    for tuple in data_seats:
        temp = {
            'row': tuple[0],
            'seat': tuple[1],
        }
        occupiedSeats.append(temp)
    print(occupiedSeats)
    Data = dict(occupiedSeats=occupiedSeats,seat_section=data_sec[0][0])
    return jsonify(status=200, tabledata=Data)

@app.route("/api/play/dates", methods=["POST"])
@cross_origin()
def get_play_dates():
    play_id = request.json.get("play_id")
    if not play_id:
        return jsonify({"error":"缺少play_id参数"}),400
    play = db.session.execute(text('select start_d, end_d from play where play_id=%d'% play_id)).fetchall()
    if not play:
        return jsonify({"error":"未找到对应的演出信息"}),404
    return jsonify({
        "start_date": play[0][0],
        "end_date": play[0][1]
    })

# 下订单
@app.route("/api/user/addorder", methods=["POST"])
@cross_origin()
def user_addorder():
    rq = request.json

    # 获取各个参数
    account_id = get_token_id(request.headers.get('token'))
    title = rq.get("title")
    data1 = db.session.execute(text('select play_id from play where title="%s"' % (title))).fetchall()
    play_id_row = data1[0]
    play_id = int(play_id_row[0])
    consphone = get_token_phone(request.headers.get('token'))
    consname = rq.get("cons_name")
    consaddre = rq.get("cons_addre")
    ticket_price_str = rq.get("ticket_price")
    ticket_price = int(ticket_price_str)
    ticket_date = rq.get("ticket_date")
    print(ticket_date)
    fetch_ticket = rq.get("fetch_ticket")
    fetch_code = random.randint(10000000, 99999999)
    create_time = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    selected_seat = rq.get("selected_seat")
    venue_size = rq.get("venue_size")
    selected_row = selected_seat[0]
    selected_seat = selected_seat[1]
    venue_info = db.session.execute(text('select venue_id from venue where size="%s"' % venue_size)).fetchall()
    venue_id = venue_info[0][0]
    data_sec = db.session.execute(text('select seat_section from seat where venue_id=%d and seat_price=%d'
                                       % (venue_id, ticket_price))).fetchall()
    seat_section = data_sec[0][0]
    # print(shop_name, order_money, order_way, cons_phone, cons_name, cons_addre)
    db.session.execute(text('insert into ticket( price, play_id, ticket_date, fetch_code, ticket_row, ticket_seat, ticket_section)'
                            ' value(%d, %d,"%s", %d, %d, %d, %d)' % (
        ticket_price, play_id, ticket_date,fetch_code,int(selected_row),int(selected_seat),int(seat_section))))
    db.session.commit()
    data = db.session.execute(
        text('select ticket_id from ticket where play_id=%d and ticket_date="%s" and ticket_row=%d and ticket_seat=%d'
             % (play_id, ticket_date, int(selected_row), int(selected_seat)))).fetchall()
    ticket_id_row = data[0]
    ticket_id = int(ticket_id_row[0])
    print(ticket_id)
    db.session.execute(text('insert into orders( ticket_id, order_time, account_id, customer_name, '
                            'customer_address, order_status, fetch_ticket) '
                            'value(%d, "%s", %d, "%s", "%s", 0, "%s")' % (
                            ticket_id, create_time, account_id, consname, consaddre, fetch_ticket)))
    db.session.commit()
    print("insert successful.")

    # db.session.execute('insert into fastfood_shop(shop_name, price, m_sale_v) values("解耦哎",10,100)')
    # db.session.commit()
    return jsonify(status=200, msg="成功创建订单")


def get_token_phone(token):
    data = auth.decode_func(token)
    phone = data['phone_number']
    return (phone)


@app.route("/api/user/unpaid", methods=["POST", "GET", "PUT", "DELETE"])
@cross_origin()
def user_unpaid():
    if request.method == 'GET':
        # rq = request.json
        account_id = get_token_id(request.headers.get('token'))
        # phone = get_token_phone(request.headers.get('token'))
        # print(phone)
        data = db.session.execute(
            text('select * from orders where order_status=0 and account_id=%d' % account_id)).fetchall()
        Data = []
        for i in range(len(data)):
            ticket_id = data[i][3]
            data2 = db.session.execute(
                text('select play_id,price,ticket_date,ticket_row,ticket_seat,ticket_section from ticket where ticket_id=%d' % ticket_id)).fetchall()
            play_id = data2[0][0]
            price = data2[0][1]
            ticket_date = data2[0][2]
            ticket_row = data2[0][3]
            ticket_seat = data2[0][4]
            ticket_section = data2[0][5]
            data3 = db.session.execute(text('select title from play where play_id=%d' % play_id)).fetchall()
            title = data3[0][0]
            data4 = db.session.execute(text('select venue_id from schedule where play_id=%d' % play_id)).fetchall()
            venue_id = data4[0][0]
            data5 = db.session.execute(text('select size from venue where venue_id=%d' % venue_id)).fetchall()
            venue_size = data5[0][0]
            dic = dict(order_id=data[i][0], order_time=data[i][1], order_status=data[i][2], ticket_id=data[i][3],
                       cons_name=data[i][5], cons_addre=data[i][6], title=title, price=price, ticket_date=ticket_date,
                       venue_size=venue_size, fetch_ticket=data[i][7], venue_id=venue_id, ticket_row=ticket_row,
                       ticket_seat=ticket_seat, ticket_section=ticket_section)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'POST':
        rq = request.json
        order_id = rq.get("order_id")
        cons_name = rq.get("cons_name")
        cons_addre = rq.get("cons_addre")
        fetch_ticket = rq.get("fetch_ticket")
        db.session.execute(
            text(
                'update orders set customer_name="%s", customer_address="%s", fetch_ticket="%s" where order_id="%d"' % (
                cons_name, cons_addre, fetch_ticket, order_id)))
        db.session.commit()
        return jsonify(status=200, msg="修改成功")
    if request.method == 'PUT':
        rq = request.json
        order_id = rq.get("order_id")
        db.session.execute(
            text('update orders set order_status=1 where order_id=%d' % order_id))
        db.session.commit()
        return jsonify(status=200, msg="更新成功")
    if request.method == 'DELETE':
        order_id = request.json.get("delete_id")
        data = db.session.execute(text('select ticket_id from orders where order_id=%d' % order_id)).fetchall()
        print(data)
        ticket_id = data[0][0]
        db.session.execute(text('delete from orders where ticket_id=%d' % ticket_id))
        db.session.commit()
        db.session.execute(text('delete from ticket where ticket_id=%d' % ticket_id))
        db.session.commit()
        return jsonify(status=200, msg="取消成功")


@app.route("/api/user/unused", methods=["POST", "GET", "DELETE","PUT"])
@cross_origin()
def user_unused():
    if request.method == 'GET':
        # phone = get_token_phone(request.headers.get('token'))
        account_id = get_token_id(request.headers.get('token'))
        data1 = db.session.execute(text('select * from orders where order_status=1 and account_id=%d' % account_id)).fetchall()
        Data = []
        for i in range(len(data1)):
            ticket_id = data1[i][3]
            data2 = db.session.execute(text('select * from ticket where ticket_id=%d' % ticket_id)).fetchall()
            play_id = data2[0][2]
            fetch_code = data2[0][4]
            ticket_row = data2[0][6]
            ticket_seat = data2[0][7]
            ticket_section = data2[0][8]
            data3 = db.session.execute(text('select * from play where play_id=%d' % play_id)).fetchall()
            data4 = db.session.execute(text('select venue_id, start_time from schedule where play_id=%d' % play_id)).fetchall()
            venue_id = data4[0][0]
            start_time = data4[0][1]
            total_start_seconds = start_time.total_seconds()
            hours = int(total_start_seconds // 3600)
            minutes = int((total_start_seconds % 3600) // 60)
            seconds = int(total_start_seconds % 60)

            # 格式化为字符串
            formatted_start_time = f"{hours:02}:{minutes:02}:{seconds:02}"
            data5 = db.session.execute(text('select size from venue where venue_id=%d' % venue_id)).fetchall()
            venue_size = data5[0][0]
            dic = dict(order_id=data1[i][0], order_time=data1[i][1], ticket_id=data1[i][3], account_id=data1[i][4],
                       cons_name=data1[i][5], cons_addre=data1[i][6], fetch_ticket=data1[i][7], ticket_section=ticket_section,
                       ticket_price=data2[0][1], start_time=formatted_start_time, fetch_code=fetch_code,
                       play_id=data2[0][2], ticket_date=data2[0][3], play_title=data3[0][1], play_poster=data3[0][2],
                       venue_size=venue_size, ticket_row=ticket_row, ticket_seat=ticket_seat, venue_id=venue_id)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'PUT':
        rq = request.json
        ticket_id = rq.get("ticket_id")
        db.session.execute(
            text('update orders set order_status=2 where ticket_id=%d' % ticket_id))
        db.session.commit()
        return jsonify(status=200, msg="取票成功")

@app.route("/api/user/used", methods=["GET", "POST"])
@cross_origin()
def user_used():
    if request.method == 'GET':
        # phone = get_token_phone(request.headers.get('token'))
        account_id = get_token_id(request.headers.get('token'))
        data1 = db.session.execute(text('select * from orders where order_status=2 and account_id=%d' % account_id)).fetchall()
        Data = []
        for i in range(len(data1)):
            ticket_id = data1[i][3]
            data2 = db.session.execute(text('select * from ticket where ticket_id=%d' % ticket_id)).fetchall()
            play_id = data2[0][2]
            ticket_row = data2[0][6]
            ticket_seat = data2[0][7]
            ticket_section = data2[0][8]
            data3 = db.session.execute(text('select * from play where play_id=%d' % play_id)).fetchall()
            data4 = db.session.execute(text('select venue_id, start_time from schedule where play_id=%d' % play_id)).fetchall()
            venue_id = data4[0][0]
            data5 = db.session.execute(text('select size from venue where venue_id=%d' % venue_id)).fetchall()
            venue_size = data5[0][0]
            start_time = data4[0][1]
            total_start_seconds = start_time.total_seconds()
            hours = int(total_start_seconds // 3600)
            minutes = int((total_start_seconds % 3600) // 60)
            seconds = int(total_start_seconds % 60)

            # 格式化为字符串
            formatted_start_time = f"{hours:02}:{minutes:02}:{seconds:02}"
            dic = dict(order_id=data1[i][0], order_time=data1[i][1], ticket_id=data1[i][3], account_id=data1[i][4],
                       cons_name=data1[i][5], cons_addre=data1[i][6], fetch_ticket=data1[i][7], ticket_section=ticket_section,
                       ticket_price=data2[0][1], start_time=formatted_start_time, venue_id=venue_id,
                       play_id=data2[0][2], ticket_date=data2[0][3], play_title=data3[0][1], play_poster=data3[0][2],
                       venue_size=venue_size, ticket_row=ticket_row, ticket_seat=ticket_seat)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == "POST":
        rq = request.json
        comment = rq.get("comment")
        ticket_id = rq.get("ticket_id")
        db.session.execute(text('update ticket set ticket_comment="%s" where ticket_id=%d' % (comment,ticket_id)))
        db.session.commit()
        return jsonify(status=200, msg="评价提交成功")


@app.route("/api/user/act_ctr", methods=["POST", "GET"])
@cross_origin()
def usermsg():
    if request.method == 'GET':
        account_id = get_token_id(request.headers.get('token'))
        data = db.session.execute(text('select * from accounts where account_id=%d' % account_id)).fetchall()
        data2 = db.session.execute(text('select COUNT(order_id) from orders where account_id=%d' % account_id)).fetchall()
        ticket_count = data2[0][0]
        data3 = db.session.execute(text('select ticket_id from orders where account_id=%d' % account_id)).fetchall()
        print(data3)
        sum_count = 0
        for ticket_id in data3:
            price = db.session.execute(text('select price from ticket where ticket_id=%d' % ticket_id[0])).fetchall()
            sum_count += price[0][0]
        print(sum_count)
        Data = dict(account_id=data[0][0], account_name=data[0][1], phone_number=data[0][2],
                    account_level=data[0][3], account_type=data[0][4], ticket_count=ticket_count, sumcount=sum_count)
        return jsonify(status=200, data=Data)
    if request.method == 'POST':
        rq = request.json
        old_phone_number = rq.get("old_phone_number")
        new_phone_number = rq.get("new_phone_number")
        account_id = get_token_id(request.headers.get('token'))
        data = db.session.execute(text('select * from accounts where account_id=%d and phone_number=%d' % (
        account_id, old_phone_number))).fetchall()
        if not data:
            return jsonify(status=1000, msg="原始手机号错误")
        else:
            db.session.execute(
                text('update accounts set phone_number=%d where account_id="%d"' % (new_phone_number, account_id)))
            db.session.commit()
            return jsonify(status=200, msg="手机号更新成功")


@app.route("/api/user/pwd_chg", methods=["POST"])
@cross_origin()
def user_pwd_chg():
    if request.method == 'POST':
        pwd = request.json.get('new_pwd')
        old_pwd = request.json.get('old_pwd')
        account_id = get_token_id(request.headers.get('token'))
        data = db.session.execute(
            text('select * from accounts where account_id=%d and password="%s"' % (account_id, old_pwd))).fetchall()
        if not data:
            return jsonify(status=1000, msg="原始密码错误")
        else:
            db.session.execute(text('update accounts set password="%s" where account_id=%d' % (pwd, account_id)))
            db.session.commit()
            return jsonify(status=200, msg="修改成功")


# manager mode
@app.route("/api/manager/shop", methods=["POST", "GET", "DELETE"])
@cross_origin()
def manager_shop():
    # 获取剧目信息
    if request.method == 'GET':
        data = db.session.execute(text('select * from play')).fetchall()
        Data = []
        for i in range(len(data)):
            play_id = data[i][0]
            data_sch = db.session.execute(text('select * from schedule where play_id=%d' % int(play_id))).fetchall()
            venue_id = data_sch[0][2]
            start_time = data_sch[0][0]

            # 计算总秒数并分解为时分秒
            total_start_seconds = start_time.total_seconds()
            hours = int(total_start_seconds // 3600)
            minutes = int((total_start_seconds % 3600) // 60)
            seconds = int(total_start_seconds % 60)

            # 格式化为字符串
            formatted_start_time = f"{hours:02}:{minutes:02}:{seconds:02}"

            end_time = data_sch[0][1]
            # 计算总秒数并分解为时分秒
            total_seconds = end_time.total_seconds()
            hours = int(total_seconds // 3600)
            minutes = int((total_seconds % 3600) // 60)
            seconds = int(total_seconds % 60)

            # 格式化为字符串
            formatted_end_time = f"{hours:02}:{minutes:02}:{seconds:02}"

            data_ven = db.session.execute(text('select * from venue where venue_id=%d' % int(venue_id))).fetchall()

            venue_type = data_ven[0][3]

            dic = dict(play_title=data[i][1], play_language=data[i][3], play_type=data[i][4],
                       start_date=data[i][5], end_date=data[i][6], start_time=formatted_start_time,
                       end_time=formatted_end_time, venue_type=venue_type, venue_id=venue_id)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'POST' and request.json.get('action') == "add":
        rq = request.json
        play_title = rq.get('play_title')
        play_language = rq.get('play_language')
        play_type = rq.get('play_type')
        start_d_str = rq.get('start_d')
        start_d = datetime.strptime(start_d_str, "%Y-%m-%d").date()
        end_d_str = rq.get('end_d')
        end_d = datetime.strptime(end_d_str, "%Y-%m-%d").date()
        start_t_str = rq.get('start_t')
        start_t = datetime.strptime(start_t_str, "%H:%M:%S")
        end_t_str = rq.get('end_t')
        end_t = datetime.strptime(end_t_str, "%H:%M:%S")

        # 处理跨天演出（如果结束时间小于开始时间，则加一天）
        if end_t < start_t:
            end_t += timedelta(days=1)

        # 计算时间差（timedelta对象）
        duration = end_t - start_t

        # 转换为总分钟数（四舍五入到整数）
        total_minutes = round(duration.total_seconds() / 60)

        # 格式化为"xxxx分钟"字符串
        duration_str = f"{total_minutes}分钟"

        venue_type = rq.get('venue_type')
        poster = "jisdhgweniv.xji"

        exist = db.session.execute(text('select * from play where title="%s"' % play_title)).fetchall()
        if not exist:
            db.session.execute(text('insert play(title,play_language,play_type,start_d,end_d,poster,play_duration) '
                                    'value("%s","%s","%s","%s","%s","%s","%s")' % (
                                    play_title, play_language, play_type, start_d, end_d,poster,duration_str)))
            db.session.commit()
            data = db.session.execute(text('select play_id from play where title="%s"' % play_title)).fetchall()
            play_id = data[0][0]
            print(play_id)
            data2 = db.session.execute(text('select venue_id from venue where size="%s"' % venue_type)).fetchall()

            venue_id = data2[0][0]
            print(venue_id)
            db.session.execute(text('insert schedule(start_time,end_time,venue_id,play_id)'
                                    'value("%s","%s",%d,%d)'
                                    % (start_t, end_t, int(venue_id), int(play_id))))
            db.session.commit()
            return jsonify(status=200, msg="添加成功")
        else:
            return jsonify(status=1000, msg="该剧目已存在")

    if request.method == 'POST' and request.json.get('action') == "change":
        rq = request.json
        play_title = rq.get('play_title')
        play_language = rq.get('play_language')
        play_type = rq.get('play_type')
        start_d_str = rq.get('start_d')
        start_d = datetime.strptime(start_d_str, "%Y-%m-%d").date()
        end_d_str = rq.get('end_d')
        end_d = datetime.strptime(end_d_str, "%Y-%m-%d").date()
        start_t_str = rq.get('start_t')
        start_t = datetime.strptime(start_t_str, "%H:%M:%S")
        end_t_str = rq.get('end_t')
        end_t = datetime.strptime(end_t_str, "%H:%M:%S")
        venue_type = rq.get('venue_type')

        data = db.session.execute(text('select play_id from play where title="%s"' % play_title)).fetchall()
        play_id = data[0][0]
        data2 = db.session.execute(text('select venue_id from venue where size="%s"' % venue_type)).fetchall()
        venue_id = data2[0][0]
        db.session.execute(
            text('update play set play_language="%s", play_type="%s", start_d="%s", end_d="%s" where title="%s" '
                 % (play_language, play_type, start_d, end_d, play_title)))
        db.session.commit()
        db.session.execute(text('update schedule set start_time="%s", end_time="%s", venue_id=%d where play_id=%d'
                                % (start_t, end_t, int(venue_id), int(play_id))))
        db.session.commit()
        return jsonify(status=200, msg="修改成功")
    if request.method == 'DELETE':
        want_delete = request.json.get('want_delete')
        data = db.session.execute(text('select play_id from play where title="%s"' % want_delete)).fetchall()
        play_id = data[0][0]
        print(play_id)
        db.session.execute(text('delete from schedule where play_id=%d' % int(play_id)))
        db.session.commit()
        db.session.execute(text('delete from play where title="%s"' % want_delete))
        db.session.commit()

        data = db.session.execute(text('select ticket_id from ticket where play_id=%d' % int(play_id))).fetchall()
        if data:
            ticket_range = data[0]
            for ticket_id in ticket_range:
                db.session.execute(text('delete from order where ticket_id=%d' % int(ticket_id))).fetchall()
                db.session.commit()

        db.session.execute(text('delete from ticket where play_id=%d' % int(play_id)))
        db.session.commit()
        return jsonify(status=200, msg="删除成功")


@app.route("/api/manager/venue", methods=["POST", "GET", "DELETE"])
@cross_origin()
def manager_server():
    if request.method == 'GET':
        data = db.session.execute(text('select * from venue')).fetchall()
        Data = []
        for i in range(len(data)):
            dic = dict(venue_id=data[i][0], venue_type=data[i][3], sec_count=data[i][1], seat_count=data[i][2])
            Data.append(dic)
        # shop_range = db.session.execute(text('select shop_name from fastfood_shop')).fetchall()
        # Shop = []
        # for i in range(len(shop_range)):
        #     dic = dict(shop_name=shop_range[i][0])
        #     Shop.append(dic)
        # print(Shop)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'POST':
        rq = request.json
        venue_id = rq.get('venue_id')
        venue_type = rq.get('venue_type')
        sec_count = rq.get('sec_count')
        seat_num = rq.get('seat_count')
        row_count = rq.get('row_count')
        seat_count = int(int(seat_num) / int(row_count))
        exist = db.session.execute(text('select * from venue where venue_id=%d' % int(venue_id))).fetchall()
        if not exist:
            db.session.execute(text('insert venue(venue_id,size,sec_count,seat_count) value(%d,"%s",%d,%d)' % (
                int(venue_id), venue_type, int(sec_count), int(seat_num))))
            db.session.commit()

            db.session.execute(text('insert seat(seat_section, seat_row, seat_seat, venue_id, seat_price)'
                                    'value(%d,%d,%d,%d,%d)'%(int(sec_count), int(row_count), int(seat_count), int(venue_id), 199)))
            db.session.commit()
            return jsonify(status=200, msg="添加成功")
        else:
            return jsonify(status=1000, msg="该编号已存在")
    if request.method == 'DELETE':
        want_delete = request.json.get('want_delete')
        db.session.execute(text('delete from venue where venue_id=%d' % want_delete))
        db.session.commit()
        return jsonify(status=200, msg="解雇成功")


@app.route("/api/manager/accounts", methods=["POST", "GET", "DELETE", "PUT", "PATCH"])
@cross_origin()
def manager_dispatcher():
    if request.method == 'GET':
        data = db.session.execute(text('select * from accounts')).fetchall()
        Data = []
        for i in range(len(data)):
            dic = dict(account_id=data[i][0], account_name=data[i][1], phone_number=data[i][2],
                       account_level=data[i][3], account_type=data[i][4])
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'POST':
        rq = request.json
        account_id = rq.get('account_id')
        account_name = rq.get('account_name')
        phone_number = rq.get('phone_number')
        exist = db.session.execute(text('select * from accounts where account_id=%d' % int(account_id))).fetchall()
        if not exist:
            db.session.execute(
                text('insert accounts(account_id,account_name,phone_number) value(%d,"%s",%d)' % (
                    account_id, account_name, int(phone_number))))
            db.session.commit()
            return jsonify(status=200, msg="添加成功")
        else:
            return jsonify(status=1000, msg="该编号已存在")
    if request.method == 'DELETE':
        want_delete = request.json.get('want_delete')
        db.session.execute(text('delete from accounts where account_id=%d' % int(want_delete)))
        db.session.commit()
        return jsonify(status=200, msg="封停成功")
    if request.method == 'PUT':
        account_id = request.json.get('account_id')
        print(account_id)
        account_data = db.session.execute(
            text('select * from accounts where account_id=%d' % int(account_id))).fetchall()
        account_type = account_data[0][4]
        new_account_type = account_type ^ 1
        db.session.execute(
            text('update accounts set account_type=%d where account_id=%d' % (int(new_account_type), int(account_id))))
        db.session.commit()
        return jsonify(status=200, msg="修改成功")
    if request.method == 'PATCH':
        account_id = request.json.get('account_id')
        account_data = db.session.execute(
            text('select * from accounts where account_id=%d' % int(account_id))).fetchall()
        account_type = account_data[0][4]
        if account_type == 0:
            return jsonify(status=1000, msg="管理员无法升级")
        else:
            account_level = account_data[0][3]
            new_account_level = account_level + 1
            db.session.execute(text(
                'update accounts set account_level=%d where account_id=%d' % (int(new_account_level), int(account_id))))
            db.session.commit()
            return jsonify(status=200, msg="升级成功")


@app.route("/api/manager/schedule", methods=["POST"])
@cross_origin()
def check_schedule():
    if request.method == 'POST':
        Data = []
        venue_id = request.json.get('venue_id')
        print(venue_id)
        play_info = db.session.execute(text('select play_id from schedule where venue_id=%d' % venue_id)).fetchall()
        # occupied_dates = set()
        for play_info_one in play_info:
            occupied_dates = []
            play_id = play_info_one[0]
            dates = db.session.execute(text('select start_d, end_d, title, play_language, play_type from play where play_id=%d'% play_id)).fetchall()
            title = dates[0][2]
            play_language = dates[0][3]
            play_type = dates[0][4]
            for date in dates:
                start = date[0]
                end = date[1]
                # start = datetime.strptime(date[0], '%Y-%m-%d')
                # end = datetime.strptime(date[1], '%Y-%m-%d')
                delta = (end - start).days + 1
                for i in range(delta):
                    current_date = start + timedelta(days=i)
                    occupied_dates.append(current_date.strftime('%Y-%m-%d'))
            dic = dict(occupied_dates=occupied_dates, play_id=play_id, play_title=title, play_language=play_language, play_type=play_type)
            Data.append(dic)
        Data.append(dict(calendar_range={'start': '2025-04-01', 'end': '2026-03-31'}))
        print(Data)
        return jsonify(status=200, tabledata=Data)


# @app.route("/api/manager/wuliu", methods=["GET"])
# @cross_origin()
# def manager_wuliu():
#     ended = request.args.get('id')
#     if ended == '0':
#         data = db.session.execute(text('select * from wuliu where ended=0')).fetchall()
#         Data = []
#         for i in range(len(data)):
#             dic = dict(order_id=data[i][0], cons_phone=data[i][1], disp_id=data[i][2], deliver_time=data[i][3])
#             Data.append(dic)
#         return jsonify(status=200, tabledata=Data)
#     else:
#         data = db.session.execute(text('select * from wuliu where ended=1')).fetchall()
#         Data = []
#         for i in range(len(data)):
#             dic = dict(order_id=data[i][0], cons_phone=data[i][1], disp_id=data[i][2], deliver_time=data[i][3])
#             Data.append(dic)
#         return jsonify(status=200, tabledata=Data)


@app.route("/api/manager/unsend", methods=["GET", "POST"])
@cross_origin()
def manager_unsend():
    if request.method == 'GET':
        data = db.session.execute(
            text('select * from orders where order_status=1 and customer_address is not null and fetch_ticket="快递派送"')).fetchall()
        Data = []
        for i in range(len(data)):
            ticket_id = data[i][3]
            account_id = data[i][4]
            data2 = db.session.execute(text('select * from ticket where ticket_id=%d' % int(ticket_id))).fetchall()
            price = data2[0][1]
            play_id = data2[0][2]
            ticket_date = data2[0][3]
            data2 = db.session.execute(text('select title from play where play_id=%d' % int(play_id))).fetchall()
            play_title = data2[0][0]
            data4 = db.session.execute(
                text('select account_level from accounts where account_id=%d' % (int)(account_id))).fetchall()
            account_level = data4[0][0]
            real_price = math.floor(price * (1 - (int)(account_level) * (1 / 10)))
            dic = dict(order_id=data[i][0], order_time=data[i][1], order_status=data[i][2], ticket_id=data[i][3],
                       account_id=data[i][4], customer_name=data[i][5], customer_address=data[i][6],
                       fetch_ticket=data[i][7], ticket_price=real_price, ticket_date=ticket_date, play_title=play_title)
            Data.append(dic)

        # disp_range = db.session.execute(text('select * from dispatcher')).fetchall()  # 获取所有的送货员就id，供选择
        # Disp_range = []
        # for i in range(len(disp_range)):
        #     dic = dict(disp_id=disp_range[i][0])
        #     Disp_range.append(dic)
        return jsonify(status=200, tabledata=Data)
    if request.method == 'POST':
        rq = request.json
        order_id = rq.get('order_id')
        # disp_id = rq.get('dispatcher_id')
        # deliver_time = rq.get('deliver_time')
        # cons_phone = db.session.execute(text('select cons_phone from oorder where order_id="%d"' % int(order_id))).first()

        db.session.execute(text('update orders set order_status=2 where order_id=%d' % int(order_id)))
        db.session.commit()
        return jsonify(status=200, msg="成功派发")


@app.route("/api/manager/unpaid", methods=["GET"])
@cross_origin()
def manager_unpaid():
    if request.method == 'GET':
        data = db.session.execute(text('select * from orders where order_status=0')).fetchall()
        Data = []
        for i in range(len(data)):
            account_id = data[i][4]
            ticket_id = data[i][3]
            data2 = db.session.execute(text('select * from ticket where ticket_id=%d' % int(ticket_id))).fetchall()
            price = data2[0][1]
            play_id = data2[0][2]
            ticket_date = data2[0][3]
            data3 = db.session.execute(text('select title from play where play_id=%d' % int(play_id))).fetchall()
            play_title = data3[0][0]
            data4 = db.session.execute(text('select account_level from accounts where account_id=%d' % (int)(account_id))).fetchall()
            account_level = data4[0][0]
            real_price = math.floor(price * (1-(int)(account_level)*(1/10)))
            dic = dict(order_id=data[i][0], order_time=data[i][1], order_status=data[i][2], ticket_id=data[i][3],
                       account_id=data[i][4], customer_name=data[i][5], customer_address=data[i][6],
                       fetch_ticket=data[i][7], ticket_price=real_price, ticket_date=ticket_date, play_title=play_title)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)


@app.route("/api/manager/allorders", methods=["GET"])
@cross_origin()
def manager_sended():
    if request.method == 'GET':
        data = db.session.execute(text('select * from orders')).fetchall()
        Data = []
        for i in range(len(data)):
            ticket_id = data[i][3]
            account_id = data[i][4]
            data2 = db.session.execute(text('select * from ticket where ticket_id=%d' % int(ticket_id))).fetchall()
            price = data2[0][1]
            play_id = data2[0][2]
            ticket_date = data2[0][3]
            data2 = db.session.execute(text('select title from play where play_id=%d' % int(play_id))).fetchall()
            play_title = data2[0][0]
            data4 = db.session.execute(
                text('select account_level from accounts where account_id=%d' % (int)(account_id))).fetchall()
            account_level = data4[0][0]
            real_price = math.floor(price * (1 - (int)(account_level) * (1 / 10)))
            dic = dict(order_id=data[i][0], order_time=data[i][1], order_status=data[i][2], ticket_id=data[i][3],
                       account_id=data[i][4], customer_name=data[i][5], customer_address=data[i][6],
                       fetch_ticket=data[i][7], ticket_price=real_price, ticket_date=ticket_date, play_title=play_title)
            Data.append(dic)
        return jsonify(status=200, tabledata=Data)


if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port='5000')
    # 开启了debug模式
