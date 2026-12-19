from datetime import datetime
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static", static_url_path="")

# ───── Хранилище в памяти (для демонстрации) ─────
users = [
    {"id": 1, "name": "Иван",  "email": "ivan@example.com"},
    {"id": 2, "name": "Мария", "email": "maria@example.com"},
]

# ───── Раздача статики ─────
@app.route("/")
def index():
    """Главная страница — статический HTML."""
    return send_from_directory("static", "index.html")


# ───── API-эндпоинты ─────

# 1. GET /api/hello?name=Иван
@app.route("/api/hello", methods=["GET"])
def api_hello():
    name = request.args.get("name", "мир")
    return jsonify({
        "message": f"Привет, {name}!",
        "method": "GET"
    })


# 2. GET /api/time
@app.route("/api/time", methods=["GET"])
def api_time():
    now = datetime.now()
    return jsonify({
        "iso": now.isoformat(),
        "date": now.strftime("%d.%m.%Y"),
        "time": now.strftime("%H:%M:%S"),
        "timestamp": int(now.timestamp())
    })


# 3. POST /api/echo  (возвращает тело запроса обратно)
@app.route("/api/echo", methods=["POST"])
def api_echo():
    data = request.get_json(silent=True)
    if data is None:
        return jsonify({"error": "Тело запроса должно быть корректным JSON"}), 400
    return jsonify({"received": data})


# 4. GET /api/users — список пользователей
@app.route("/api/users", methods=["GET"])
def api_get_users():
    return jsonify({"count": len(users), "users": users})


# 5. POST /api/users — создать пользователя
@app.route("/api/users", methods=["POST"])
def api_create_user():
    data = request.get_json(silent=True) or {}
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error": "Поле 'name' обязательно"}), 400

    new_user = {
        "id": (max(u["id"] for u in users) + 1) if users else 1,
        "name": name,
        "email": data.get("email", "")
    }
    users.append(new_user)
    return jsonify(new_user), 201


# ───── Обработка ошибок ─────
@app.errorhandler(404)
def not_found(_e):
    return jsonify({"error": "Not found"}), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)