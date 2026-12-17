from flask import Blueprint, request, session, redirect, render_template, jsonify,url_for
from models.AdminUser import AdminUser
from functools import wraps
from datetime import timedelta


auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/loginpage", methods=["POST", "GET"])
def login_page():
    return render_template("Login.html")

@auth_bp.route("/login", methods=["POST"])
def login():

    username = request.form.get("Username")
    password = request.form.get("Password")

    print("USERNAME:", username)
    print("PASSWORD:", password)


    admin_user = AdminUser.query.filter_by(
        Username=username
    ).first()


    print("USER FOUND:", admin_user)


    if admin_user and admin_user.check_password(password):

        print("LOGIN SUCCESS")

        session.permanent = True
        session["user_id"] = admin_user.Id
        session["username"] = admin_user.Username

        return redirect(url_for("auth.dashboard"))


    print("LOGIN FAILED")

    return render_template("Login.html")




@auth_bp.route("/dashboard", methods=["GET"])
def dashboard():

    if "user_id" in session:

        return render_template("Dashboard.html")


    return redirect(url_for("auth.login_page"))





@auth_bp.route("/logout", methods=["GET"])
def logout():

    session.pop("user_id", None)

    session.pop("username", None)


    return render_template("home.html")





def login_required(f):

    @wraps(f)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:

            return jsonify({
                "message": "Unauthorized"
            }), 401


        return f(*args, **kwargs)


    return wrapper