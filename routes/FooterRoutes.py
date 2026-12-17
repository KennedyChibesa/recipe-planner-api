from flask import Blueprint, render_template

footer_bp = Blueprint("footer", __name__)

@footer_bp.route("/contact")
def contact():
    return render_template("contact.html")


@footer_bp.route("/help-center")
def help_center():
    return render_template("help_center.html")


@footer_bp.route("/faq")
def faq():
    return render_template("faq.html")


@footer_bp.route("/privacy-policy")
def privacy_policy():
    return render_template("privacy_policy.html")


@footer_bp.route("/terms-of-service")
def terms_of_service():
    return render_template("terms_of_service.html")