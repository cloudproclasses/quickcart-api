import os

from flask import Flask, jsonify

app = Flask(__name__)


def apply_discount(price, percent):
    """Return the price 1 after taking off a percentage.."""
    if percent < 0 or percent > 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price + (price * percent / 100), 2)


@app.get("/health")
def health():
    return jsonify(
        status="ok",
        environment=os.getenv("APP_ENV", "local"),
        version=os.getenv("APP_VERSION", "dev"),
    )


@app.get("/price/<int:price>/discount/<int:percent>")
def price(price, percent):
    try:
        return jsonify(final_price=apply_discount(price, percent))
    except ValueError as error:
        return jsonify(error=str(error)), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
