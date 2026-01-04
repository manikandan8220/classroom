from flask import Blueprint, render_template, request, redirect, session, url_for
from app.models.user import User
from app.extensions import db
import re

auth_bp = Blueprint("auth_bp", __name__)

# ---------------- LOGIN ----------------
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    errors = {}
    email = ""

    if request.method == "POST":
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")

        # Email validation
        if not email:
            errors["email"] = "Email is required"
        elif email != email.lower():
            errors["email"] = "Email must be in lowercase only"

        # Password validation
        if not password:
            errors["password"] = "Password is required"

        if not errors:
            user = User.query.filter_by(email=email).first()
            if user and user.check_password(password):
                session.clear()
                session["user_id"] = user.id
                session["role"] = user.role
                return redirect(url_for("course.dashboard"))
            else:
                errors["general"] = "Invalid email or password"

    return render_template("login.html", errors=errors, email=email)


# ---------------- REGISTER ----------------
@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    errors = {}
    name = email = role = ""

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "")
        role = request.form.get("role", "")

        # Name
        if not name:
            errors["name"] = "Name is required"

        # Email
        if not email:
            errors["email"] = "Email is required"
        elif email != email.lower():
            errors["email"] = "Email must be lowercase only"
        elif not re.match(r"^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$", email):
            errors["email"] = "Invalid email format"
        elif User.query.filter_by(email=email).first():
            errors["email"] = "Email already registered"

        # Password
        if not password:
            errors["password"] = "Password is required"
        elif "@" not in password:
            errors["password"] = "Password must contain @ symbol"

        # Role
        if not role:
            errors["role"] = "Please select a role"

        if not errors:
            user = User(name=name, email=email, role=role)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            return redirect(url_for("auth_bp.login"))

    return render_template(
        "register.html",
        errors=errors,
        name=name,
        email=email,
        role=role
    )
