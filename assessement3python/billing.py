def calculate_bills(*charges, gst=5):
    total = sum(charges)
    return total + total*gst / 100