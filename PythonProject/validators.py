class ValidationError(Exception):
    pass


def validate_marks(m):
    m = float(m)
    if m < 0 or m > 100:
        raise ValidationError("Marks must be between 0 and 100")
    return m


def validate_attendance(a):
    a = float(a)
    if a < 0 or a > 100:
        raise ValidationError("Attendance must be between 0 and 100")
    return a