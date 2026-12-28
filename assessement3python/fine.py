def calculate_Fine(days,rate=5):
    if days < 0:
        raise ValueError("days cannot be negative!")
    return days * rate