from functools import wraps

from flask import Blueprint, flash, redirect, render_template, request, session, url_for

from services.user_service import UserService


admin_bp = Blueprint("admin", __name__, url_prefix="/admin")
user_service = UserService()


def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if "admin_id" not in session:
            flash("Debes iniciar sesión como administrador.", "warning")
            return redirect(url_for("auth.login"))
        return view(**kwargs)

    return wrapped_view


@admin_bp.route("/dashboard")
@login_required
def dashboard():
    users = user_service.list_users()
    return render_template("admin/dashboard.html", users=users)


@admin_bp.route("/users/new", methods=["GET", "POST"])
@login_required
def create_user():
    if request.method == "POST":
        try:
            user_service.create_user(
                nombre=request.form.get("nombre", ""),
                email=request.form.get("email", ""),
                rol=request.form.get("rol", ""),
                password=request.form.get("password", ""),
                allow_admin_role=True,
            )
            flash("Usuario creado correctamente.", "success")
            return redirect(url_for("admin.dashboard"))
        except ValueError as error:
            flash(str(error), "danger")

    return render_template("admin/user_form.html", user=None, mode="create")


@admin_bp.route("/users/<int:user_id>/edit", methods=["GET", "POST"])
@login_required
def edit_user(user_id):
    user = user_service.get_user(user_id)
    if not user:
        flash("El usuario solicitado no existe.", "warning")
        return redirect(url_for("admin.dashboard"))

    if request.method == "POST":
        try:
            user_service.update_user(
                user_id=user_id,
                nombre=request.form.get("nombre", ""),
                email=request.form.get("email", ""),
                rol=request.form.get("rol", ""),
                password=request.form.get("password", ""),
                allow_admin_role=True,
            )
            flash("Usuario actualizado correctamente.", "success")
            return redirect(url_for("admin.dashboard"))
        except ValueError as error:
            flash(str(error), "danger")
            user = user_service.get_user(user_id)

    return render_template("admin/user_form.html", user=user, mode="edit")


@admin_bp.route("/users/<int:user_id>/delete", methods=["POST"])
@login_required
def delete_user(user_id):
    user_service.delete_user(user_id)
    flash("Usuario eliminado correctamente.", "success")
    return redirect(url_for("admin.dashboard"))
