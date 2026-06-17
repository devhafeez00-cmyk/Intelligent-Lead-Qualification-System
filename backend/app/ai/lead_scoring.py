def calculate_score(lead):

    score = 0

    if lead.budget:

        if lead.budget > 10000:
            score += 40

        elif lead.budget > 5000:
            score += 25

        else:
            score += 10

    if lead.company:
        score += 20

    if lead.email:
        score += 10

    score += 30

    return min(score, 100)s