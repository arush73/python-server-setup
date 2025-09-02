from flask import Blueprint
from controllers.healthcheck_controllers import healthCheck 

router = Blueprint("healthcheck", __name__)

router.route("/",methods =["GET"])(healthCheck)

healthcheck_router = router

