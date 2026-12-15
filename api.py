from flask import Flask, request, jsonify, Blueprint

import backend_API

app = Flask(__name__)

api = Blueprint('api', __name__)

@app.route('/api/v1/activities')
def acitvities():
    activity_data = {
        "name" : "Bowling",
        "info" : " Bowling i malmö ",
        "bild" : "image.jpg",
        "kategori": "innomhus"
        }
    return jsonify(activity_data), 200

