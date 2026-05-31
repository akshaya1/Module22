from flask import Flask, request

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "1234"

@app.route('/')
def home():
    return '''
    <form action="/login">
        Username: <input name="username"><br>
        Password: <input name="password" type="password"><br>
        <input type="submit">
    </form>
    '''

@app.route('/login')
def login():
    user = request.args.get("username")
    pwd = request.args.get("password")

    if user == USERNAME and pwd == PASSWORD:
        return "Login Successful"
    else:
        return "Invalid Login"

app.run(debug=True)