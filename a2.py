from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Weather Predictor</h2>
    <form action="/weather">
        Temperature: <input type="number" name="temp">
        <input type="submit">
    </form>
    '''

@app.route('/weather')
def weather():
    temp = int(request.args.get('temp'))

    if temp > 30:
        return "Hot Day"
    elif temp > 20:
        return "Pleasant Weather"
    else:
        return "Cold Day"

app.run(debug=True)