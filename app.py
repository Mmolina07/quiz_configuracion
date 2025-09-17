from flask import Flask, jsonify, abort

days = [
    {"id": 1, "name": "lunedi"},
    {"id": 2, "name": "martedi"},
    {"id": 3, "name": "miercoledi"},
    {"id": 4, "name": "giovedi"},
    {"id": 5, "name": "venerdi"},
    {"id": 6, "name": "Sabato"},
    {"id": 7, "name": "Domenica"},
]

app = Flask(__name__)


@app.route("/", methods=["GET"])
def get_days():
    return jsonify(days)


@app.route("/<int:day_id>", methods=["GET"])
def get_day(day_id):
    day = [day for day in days if day["id"] == day_id]
    if len(day) == 0:
        abort(404)
    return jsonify({"day": day[0]})


@app.route("/", methods=["POST"])
def post_days():
    return jsonify({"success": True}), 201


# New method get
@app.route("/name/<string:day_name>", methods=["GET"])
def get_day_by_name(day_name):
    day = [day for day in days if day["name"].lower() == day_name.lower()]
    if len(day) == 0:
        abort(404)
    return jsonify({"day": day[0]})


# New method post
@app.route("/add", methods=["POST"])
def add_day():
    from flask import request

    new_day = request.json
    if not new_day or "id" not in new_day or "name" not in new_day:
        abort(400)
    days.append(new_day)
    return jsonify({"success": True, "day": new_day}), 201


if __name__ == "__main__":
    app.run(debug=True)
