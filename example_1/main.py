from datetime import datetime, timedelta
from flask import Flask
import random
import re

app = Flask(__name__)


@app.route("/hello_world")
def hello():
    return "Hello, World!"


cars_list = ["Chevrolet", "Renault", "Ford", "Lada"]


@app.route("/cars")
def cars():
    global cars_list
    container = ", ".join(cars_list)
    return f"{container}"


cats_list = ["Kornish Rex", "Russian Blue", "Scottish fold", "Maine Coon", "Munchkin"]


@app.route("/cats")
def random_cats():
    global choice_cats, cats_list
    choised_cats = random.choice(cats_list)
    return f"Cat breed: {choised_cats}"


@app.route("/gettime/now")
def correct_time():
    time_now = datetime.now().utcnow()
    return f"Time now is {time_now}"


@app.route("/gettime/future")
def time_in_future():
    time_now = datetime.now().utcnow()
    count_hours = random.randint(1, 12)
    time_future = time_now + timedelta(hours=count_hours)
    return f"Time an {count_hours} hour(s) ahead {time_future}"


count_times = 0


@app.route("/get_random_word")
def get_word():
    with open("Lorem.txt", "r", encoding="utf-8") as f:
        text = f.read()

    words = re.findall(r"\b[\w']+b", text)
    random_word = random.choice(words) if words else None
    return random_word


@app.route("/counter")
def count():
    global count_times
    count_times += 1
    return f"Nums of open this page: {count_times}"


if __name__ == "__main__":
    app.run(debug=False, host="0.0.0.0", port=8080)
