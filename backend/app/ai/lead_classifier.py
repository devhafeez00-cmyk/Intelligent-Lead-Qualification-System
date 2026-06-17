def classify(score):

    if score >= 80:
        return "HOT"

    if score >= 50:
        return "WARM"

    return "COLD"