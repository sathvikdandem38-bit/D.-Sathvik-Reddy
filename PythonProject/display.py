from analytics import predict_risk
from text_analysis import analyze_remarks


def display_student(s):
    print("\n--- Student Details ---")
    print("ID:", s.sid)
    print("Name:", s.name)
    print("Class:", s.student_class)
    print("Marks:", s.marks)
    print("Attendance:", s.attendance)
    print("Average:", round(s.average(), 2))
    print("Risk:", predict_risk(s))

    pos, neg = analyze_remarks(s)
    print("Positive Words:", pos, "| Negative Words:", neg)