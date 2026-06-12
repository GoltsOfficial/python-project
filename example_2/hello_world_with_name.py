from flask import Flask
from datetime import datetime

app = Flask(__name__)

DAYS_RU = {
    0: "понедельнику",
    1: "вторнику",
    2: "среде",
    3: "четвергу",
    4: "пятнице",
    5: "субботе",
    6: "воскресенью",
}


@app.route("/hello-world/<name>")
def hello_world(name: str) -> str:
    current_weekday = datetime.today().weekday()
    day = DAYS_RU[current_weekday]
    return f"Привет, {name}. Хорошего {day}!"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
