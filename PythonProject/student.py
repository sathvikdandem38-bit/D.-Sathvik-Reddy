from validators import validate_marks, validate_attendance


class Student:
    def __init__(self, sid, name, gender, student_class):
        self.sid = sid
        self.name = name
        self.gender = gender
        self.student_class = student_class
        self.marks = {}
        self.attendance = 0
        self.remarks = []

    def add_marks(self, subject, score):
        self.marks[subject] = validate_marks(score)

    def set_attendance(self, percent):
        self.attendance = validate_attendance(percent)

    def add_remark(self, remark):
        self.remarks.append(remark)

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def to_dict(self):
        return {
            "sid": self.sid,
            "name": self.name,
            "gender": self.gender,
            "class": self.student_class,
            "marks": self.marks,
            "attendance": self.attendance,
            "remarks": self.remarks
        }

    @staticmethod
    def from_dict(data):
        s = Student(data["sid"], data["name"], data["gender"], data["class"])
        s.marks = data["marks"]
        s.attendance = data["attendance"]
        s.remarks = data["remarks"]
        return s