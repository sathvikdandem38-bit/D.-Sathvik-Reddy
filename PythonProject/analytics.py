import statistics


def class_average(students):
    avgs = [s.average() for s in students if s.marks]
    return statistics.mean(avgs) if avgs else 0


def topper(students):
    return max(students, key=lambda s: s.average(), default=None)


def weak_students(students):
    return [s for s in students if s.average() < 40]


def predict_risk(student):
    if student.average() < 40 or student.attendance < 50:
        return "High Risk"
    elif student.average() < 60:
        return "Medium Risk"
    return "Low Risk"