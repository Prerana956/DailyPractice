def delivery_charges(km):
    if km < 0:
        raise ValueError("km cannot be negative")
    return max(30, km * 10)