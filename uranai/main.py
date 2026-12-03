from flask import Flask, render_template, request
from datetime import datetime

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/uranai")
def uranai():
    return render_template("uranai_form.html")


@app.route("/uranai/play", methods=["POST"])
def uranai_play():
    name = request.form.get("name", "").strip()
    birthday_str = request.form.get("birthday", "").strip()

    # 入力不備チェック
    if not name or not birthday_str:
        return "入力不備で占えませんでした"

    try:
        today_int = int(datetime.now().strftime("%Y%m%d"))

        birth_date = datetime.strptime(
            birthday_str,
            "%Y-%m-%d"
        )
        birth_int = int(
            birth_date.strftime("%Y%m%d")
        )

        results_table = [5, 1, 3, 2, 4]

        diff = abs(today_int - birth_int)
        index = (diff * len(name)) % 5
        rank = results_table[index]

        return f"占い結果: {rank}"

    except ValueError:
        return "入力不備で占えませんでした"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)