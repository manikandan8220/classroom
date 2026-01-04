from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.models.course import Course
from app.extensions import db

course_bp = Blueprint("course", __name__)


# ================= DASHBOARD =================


@course_bp.route("/dashboard")
def dashboard():
    courses = Course.query.all()
    return render_template("dashboard.html", courses=courses)


# ================= CREATE COURSE =================

@course_bp.route("/create-course", methods=["POST"])
def create_course():
    title = request.form.get("title")

    if not title:
        flash("Course title cannot be empty", "danger")
        return redirect(url_for("course.dashboard"))

    course = Course(
        title=title,
        educator_id=1  
    )

    db.session.add(course)
    db.session.commit()

    flash("Course created successfully", "success")
    return redirect(url_for("course.dashboard"))


# ================= DELETE COURSE =================


@course_bp.route("/delete-course/<int:id>", methods=["POST"])
def delete_course(id):
    course = Course.query.get_or_404(id)

    db.session.delete(course)
    db.session.commit()

    flash("Course deleted successfully", "success")
    return redirect(url_for("course.dashboard"))

