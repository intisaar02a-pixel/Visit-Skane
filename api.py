from flask import Flask, request, jsonify, Blueprint
import API_handler

app = Flask(__name__)

api = Blueprint('api', __name__)

ratings = {}

@api.route('/api/v1/activities')
def get_activties():
    city = request.args.get("city")
    date = request.args.get("date")
    latitude = request.args.get("latitude", type=float)
    longitude = request.args.get("longitude", type=float)

    activites = API_handler.get_activities_for_day(city, date, latitude, longitude)

    for activity in activites: # lägger till en rating för varje activity
        activity["rating"] = ratings.get(activity["id"]) #none om ingen lagd 

    return jsonify(activites), 200


@api.route('/api/v1/activity')
def get_specific_activity():
    activity_id = request.args.get("id")

    if not activity_id:
        return jsonify({"error": "Activity ID is not found"}), 400
    
    activity = API_handler.get_specific_activity(activity_id)

    if activity is None:
        return jsonify({"error": "Activity not found"}), 404 
    
    activity["rating"] = ratings.get(activity_id)
    
    return jsonify(activity), 200

@api.route('/api/v1/ratings', methods=['POST'])
def rate_activity():

    data = request.get_json(silent=True) #kaster ej fel om data ej är json ist'ället blir data tom

    if data is None:
        data = {}

    activity_id = data.get("id")
    stars = data.get("stars")

    if not activity_id or stars not in [1, 2, 3, 4, 5]: #kontroll med felmedelande
        return jsonify({"error": "Not valid rating"}), 400
    
    ratings[activity_id] = stars 

    return jsonify({"id": activity_id, "stars": stars}), 200

