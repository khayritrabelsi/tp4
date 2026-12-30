from flask import Flask, jsonify

from app import addition


api = Flask(__name__)


@api.get("/health")
def health():
    return jsonify(status="ok")


@api.get("/add/<int:a>/<int:b>")
def add(a, b):
    return jsonify(result=addition(a, b))
