import uuid
from app.extensions import db

class Meeting(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    course_id = db.Column(db.Integer, nullable=False)
    meeting_code = db.Column(db.String(50), unique=True, nullable=False)

    def __init__(self, course_id):
        self.course_id = course_id
        self.meeting_code = str(uuid.uuid4())[:8]


from datetime import datetime

class Meeting:
    def __init__(self):
        self.room_id = str(uuid.uuid4())[:8]
        self.created_at = datetime.now()
