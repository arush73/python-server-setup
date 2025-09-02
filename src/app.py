from flask import Flask
from routes.healthcheck_routes import healthcheck_router
from routes.auth_routes import auth_router
app = Flask(__name__)

@app.route("/")
def hello_world(): 
    return "hii welcome to the server"

app.register_blueprint(healthcheck_router, url_prefix="/api/v1/healthcheck")
app.register_blueprint(auth_router, url_prefix = "/api/v1/auth")


