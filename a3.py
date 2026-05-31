from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>My Location</h2>
    <a href="https://maps.google.com">
        Open Google Maps
    </a>
    '''

app.run(debug=True)