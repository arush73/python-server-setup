from flask import request,jsonify

def register():
    return jsonify("reached the auth register controller")

def login():
    return jsonify("reached the auth login controller")
