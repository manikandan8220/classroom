from flask import Blueprint, render_template

classroom_bp = Blueprint("classroom", __name__)

@classroom_bp.route("/classroom/<int:id>")
def classroom(id):
    return render_template("classroom.html", room_id=id)


from flask import Blueprint, render_template, redirect, url_for
from app.models.meeting import Meeting
from app.extensions import socketio
from flask_socketio import join_room, leave_room, emit

rooms = {}

@socketio.on("join_room")
def join(data):
    room = data["room"]
    join_room(room)

    rooms[room] = rooms.get(room, 0) + 1
    emit("user_count", rooms[room], room=room)

@socketio.on("leave_room")
def leave(data):
    room = data["room"]
    rooms[room] -= 1
    emit("user_count", rooms[room], room=room)

@socketio.on("signal")
def signal(data):
    emit("signal", data, room=data["room"], include_self=False)
