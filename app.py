from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

MILES_TO_KM = 1.609344


def miles_to_km(miles: float) -> float:
    """Переводит мили в километры."""
    return miles * MILES_TO_KM


@app.route("/", methods=["GET", "POST"])
def index():
    """Веб-страница с формой."""
    result = None
    error = None
    miles_value = ""

    if request.method == "POST":
        miles_value = request.form.get("miles", "").strip()
        try:
            miles = float(miles_value)
            if miles < 0:
                raise ValueError("Расстояние не может быть отрицательным")
            km = miles_to_km(miles)
            result = f"{miles:g} миль = {km:.3f} км"
        except ValueError as e:
            error = f"Ошибка: {e or 'введите корректное число'}"

    return render_template(
        "index.html", result=result, error=error, miles_value=miles_value
    )


@app.route("/api/convert")
def api_convert():
    """JSON API: /api/convert?miles=10"""
    raw = request.args.get("miles")
    if raw is None:
        return jsonify({"error": "Параметр 'miles' обязателен"}), 400
    try:
        miles = float(raw)
        if miles < 0:
            raise ValueError("Расстояние не может быть отрицательным")
    except ValueError:
        return jsonify({"error": "Некорректное число"}), 400

    return jsonify(
        {
            "miles": miles,
            "kilometers": round(miles_to_km(miles), 3),
        }
    )


if __name__ == "__main__":
    # host=0.0.0.0 нужен для работы внутри Docker/хостингов
    app.run(host="0.0.0.0", port=5000, debug=True)