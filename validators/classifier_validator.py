VALID_LABELS = ["Positive", "Negative", "Neutral"]

def validate_label(output):
    output = output.strip()
    return output in VALID_LABELS