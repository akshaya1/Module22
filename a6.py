from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def register():
    return '''
    <h2>Registration Form</h2>
    <form action="/success">
        Name: <input name="name"><br><br>
        Email: <input name="email"><br><br>
        <input type="submit">
    </form>
    '''

@app.route('/success')
def success():
    name = request.args.get("name")
    email = request.args.get("email")

    return f"Registered Successfully!<br>Name: {name}<br>Email: {email}"

app.run(debug=True)