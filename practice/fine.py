def calculate_fine(days_late):
    if days_late <= 0:
        return 0
    return days_late * 5               # Rs.5 per day