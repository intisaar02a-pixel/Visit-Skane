from flask import Flask, request, jsonify, Blueprint
import backend_API

app = Flask(__name__)

api = Blueprint('api', __name__)
@app.route('/api/v1/activities')
def get_activties():
    city = request.args.get("city")
    
    raw_activities = backend_API.get_all_activities(city_name)
    city_activities = backend_API.search_activities(city_name, raw_activities)

    activity_list = []
    for raw_activity in city_activities:
        nodes, activity_root = backend_API.get_graph_data(raw_activities)
        if activity_root:
            activity_list.append({
                "id": activity_root.get("@id"),
                "name": activity_root.get("schema:name")
            })

    return jsonify(activity_list), 200
