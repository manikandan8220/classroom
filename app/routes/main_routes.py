from flask import Blueprint, render_template, session, redirect, url_for
import uuid

main_bp = Blueprint("main_bp", __name__)

@main_bp.route("/")
def overview():
    # Default page is overview
    return render_template("overview.html")







@main_bp.route("/create-meeting")
def create_meeting():
    code = uuid.uuid4().hex[:8]
    return redirect(f"/join/{code}")

@main_bp.route("/instant-meeting")
def instant_meeting():
    code = uuid.uuid4().hex[:8]
    return redirect(f"/join/{code}")

@main_bp.route("/schedule-meeting", methods=["GET", "POST"])
def schedule_meeting():
    if request.method == "POST":
        date = request.form["date"]
        time = request.form["time"]
        code = uuid.uuid4().hex[:8]
        return render_template("schedule.html",
                               code=code,
                               date=date,
                               time=time)
    return render_template("schedule.html")

@main_bp.route("/join/<code>")
def join_meeting(code):
    return render_template("meeting_room.html", code=code)
