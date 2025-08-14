from flask import Flask, jsonify, render_template
import random
from affirmations import affirmations

app = Flask(__name__)

@app.route("/affirmation", methods=["GET"])
def get_affirmation_json():
    return jsonify({"affirmation": random.choice(affirmations)})

@app.route("/", methods=["GET"])
def homepage():
    return render_template("index.html", affirmation=random.choice(affirmations))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
