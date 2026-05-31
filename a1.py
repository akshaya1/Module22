from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Age Calculator</h2>
    <form action="/age">
        Birth Year: <input type="number" name="year">
        <input type="submit" value="Calculate">
    </form>
    '''

@app.route('/age')
def age():
    year = int(request.args.get('year'))
    age = 2025 - year
    return f"Your Age is {age}"

app.run(debug=True)