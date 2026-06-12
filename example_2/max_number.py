from flask import Flask
from typing import List

app = Flask(__name__)


@app.route("/max-number/<nums>")
def max_number(nums: str) -> str:
    try:
        numbers: List[int] = list(map(int, nums.split(",")))

        if not numbers:
            return "Error: No numbers provided"

        max_num = max(numbers)
        return f"Max num: {max_num}"

    except ValueError:
        return "Error: All values must be integers"
    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8080)
