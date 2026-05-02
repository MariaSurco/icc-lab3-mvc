from flask import Blueprint, flash, redirect, render_template, request, url_for

from services.user_service import UserService


public_bp = Blueprint("public", __name__)
user_service = UserService()


@public_bp.route("/")
def index():
    return redirect(url_for("public.register"))


@public_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        try:
            user_service.create_user(
                nombre=request.form.get("nombre", ""),
                email=request.form.get("email", ""),
                rol=request.form.get("rol", ""),
                password=request.form.get("password", ""),
                allow_admin_role=True,
            )
            flash("Registro exitoso. Tu cuenta fue creada correctamente.", "success")
            return redirect(url_for("public.register"))
        except ValueError as error:
            flash(str(error), "danger")

    return render_template("public/register.html")
