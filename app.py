from datetime import datetime
import logging
from flask import Flask, request, render_template

app = Flask(__name__)

# Настройка логирования: запись в файл app.log с временем и сообщением
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/beacon")
def beacon():
    return render_template("beacon.html")


@app.route("/steal")
def steal():
    # Получаем значение параметра 'code' из строки запроса
    flag = request.args.get("flag")

    if flag is not None:
        with open("flag.log", "a", encoding="utf-8") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{timestamp} - flag: {flag}\n")
        return "ok", 200
    else:
        # Если параметр отсутствует, возвращаем ошибку
        return "Параметр 'code' не найден.", 400


@app.route("/ping")
def ping():
    user_agent = request.args.get("ua")
    refferer = request.args.get("ref")

    with open("beacon.log", "a", encoding="utf-8") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{timestamp} - user_agent: {user_agent} reff: {refferer}\n")

    return "ok", 200


if __name__ == "__main__":
    # Запускаем сервер на всех интерфейсах, порт 5000
    app.run(host="0.0.0.0", port=5000, debug=True)
