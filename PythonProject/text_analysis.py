positive_words = ["good", "excellent", "well", "improved"]
negative_words = ["poor", "bad", "weak", "low"]


def analyze_remarks(student):
    text = " ".join(student.remarks).lower()
    pos = sum(text.count(w) for w in positive_words)
    neg = sum(text.count(w) for w in negative_words)
    return pos, neg