from flask import Flask, render_template, Blueprint
from api import api

app = Flask(__name__)

app.register_blueprint(api)

@app.route('/')
def index(): 
    return render_template('index.html')

@app.route('/activities')
def activities(): 
    return render_template('activities.html')

@app.route('/activity/city')
def activityCity():
    return render_template('city-date.html')

if __name__ == "__main__":
    app.run( port=5001, debug=True )