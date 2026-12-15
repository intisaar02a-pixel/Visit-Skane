from flask import Flask, request, jsonify
import backend_API

app = Flask(__name__)


@app.route('/api/v1/activities')
def acitvities():
    activity_data = {
        "namne" : "Bowling",
        "info" : " Bowling i malmö ",
        "bild" : "image.jpg",
        "kategori": "innomhus"
        }
    return jsonify(activity_data), 200

if __name__ ==  "__main__": 
    app.run(debug=True)