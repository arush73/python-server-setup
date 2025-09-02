from flask import request,jsonify

def healthCheck():
    return jsonify("The server is working fine!!!!")