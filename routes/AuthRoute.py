from flask import Blueprint,request,session,redirect,render_template,jsonify
from models.AdminUser import AdminUser
from functools import wraps


auth_bp = Blueprint("auth" , __name__)

@auth_bp.route("/login" , methods = ["POST","GET"])
def login  ():

    if request.method == "GET":
         return jsonify({"message": "Send POST username & password"})
     
    username = request.form.get("Username")
    password = request.form.get("Password")
    
    if not username or not password:
        return jsonify({"message" : "username or password missing"})

    admin_user = AdminUser.query.filter_by(Username = username ).first()

    if admin_user and admin_user.check_password(password):
        session['user_id'] = admin_user.Id
        return jsonify({"message" : "loggin successfull....... session created"}) # take to dashbord 
    
    return jsonify({"message" : "Login failed"}) # take to home 

@auth_bp.route("/dashboard" , methods= ["GET"])
def dashboard():
    if 'user_id' in session:
        return render_template("")
    
    return redirect("")

@auth_bp.route("/logout",methods = ["GET"])
def logout ():
    session.pop('user_id',None)
    return jsonify({
        "message": "Logged out successfully"
    }) #to home 

def login_required(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({"message": "unauthorized"})
        return f(*args, **kwargs)
    return wrapper