from flask import Flask

app = Flask(__name__)

@app.route('/')
def login():
    return '''
    <h2>Login Form</h2>
    <form>
        Username: <input type="text"><br><br>
        Password: <input type="password"><br><br>
        <input type="submit" value="Login">
    </form>
    '''

app.run(debug=True)