from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from services.auth_service import AuthService


auth_bp = Blueprint("auth", __name__)
auth_service = AuthService()


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        admin = auth_service.authenticate(
            email=request.form.get("email", ""),
            password=request.form.get("password", ""),
        )

        if admin:
            session.clear()
            session["admin_id"] = admin["id"]
            session["admin_nombre"] = admin["nombre"]
            flash("Bienvenido al panel de administración.", "success")
            return redirect(url_for("admin.dashboard"))

        flash("Credenciales de administrador inválidas.", "danger")

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    flash("Sesión cerrada correctamente.", "info")
    return redirect(url_for("auth.login"))
