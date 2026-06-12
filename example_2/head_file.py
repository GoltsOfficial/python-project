from flask import Flask
import os

app = Flask(__name__)


@app.route("/head_file/<int:size>/<path:relative_path>")
def head_file(size: int, relative_path: str):
    abs_path = os.path.abspath(relative_path)
    try:
        with open(abs_path, "r", encoding="utf-8") as file:
            text = file.read(size)
    except FileNotFoundError:
        return "File not found", 404
    else:
        return f"<b>{abs_path}</b> {len(text)}<br>{text}"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
