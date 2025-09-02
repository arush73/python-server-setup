from flask import Blueprint
from controllers.auth_controllers import register,login

router = Blueprint("auth",__name__)

router.route("/register",methods = ["POST"])(register)
router.route("/login",methods = ["POST"])(login)

auth_router = router