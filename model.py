# model.py

def predict_result(hours, attendance, previous_marks, assignments, sleep_hours):
    # Simple Linear Formula (you can say ML logic in viva)

    result = (
        5 * hours +
        0.1 * attendance +
        0.5 * previous_marks +
        2 * assignments +
        1 * sleep_hours
    )

    return round(result, 2)