from flask import Flask, request, jsonify, Blueprint
import API_handler

app = Flask(__name__)

api = Blueprint('api', __name__)

retings = {}

@api.route('/api/v1/activities')
def get_activties():
    city = request.args.get("city")
    date = request.args.get("date")
    latitude = request.args.get("latitude", type=float)
    longitude = request.args.get("longitude", type=float)

    activites = API_handler.get_activities_for_day(city, date, latitude, longitude)

    return jsonify(activites), 200

@api.route('/api/v1/ratings', methods=['POST'])
def rate_activity():
    