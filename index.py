from flask import Flask, request
from json import dumps, loads

# print("index.py", __name__) # 내부 식별자

app = Flask(__name__)

@app.route('/')
def hello_world():
    return 'Hello World!'

@app.route('/greeting')
def handle_greeting():
    # 이거 호출할 때 querystring으로 target을 넘길건데 출력해봐
    if target := request.args.get('target', default=''):
        print(request.args.get(target))
    return {"success": True, "message": "Hello World!"}

@app.route('/user/<name>')
def handle_user_name(name):
    print(name)
    return {"success": False}

@app.route('/message', methods=['POST'])
def handle_message_post():
    print(request.data, type(request.data))
    r = loads(request.data)
    print(r["talker"], r["content"])
    return {"success": True}

@app.route('/simulate', methods=['POST'])
def handle_simulate_post():
    req = request.get_json()    #body가 알아서 뽑힌다
    print(req, type(req))
    print(req["count"], req["objective"])
    return {"success": True, "echo": req}

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001)
