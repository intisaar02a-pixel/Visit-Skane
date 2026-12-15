from flask import Flask, request, jsonify, Blueprint
import backend_API

app = Flask(__name__)

api = Blueprint('api', __name__)

@api.route('/api/v1/activities')
def get_activties():
    city = request.args.get("city")
    date = request.args.get("date")
    latitude = request.args.get("latitude", type=float)
    longitude = request.args.get("longitude", type=float)

    activites = backend_API.get_activities_for_day(city, date, latitude, longitude)

    return jsonify(activites), 200


