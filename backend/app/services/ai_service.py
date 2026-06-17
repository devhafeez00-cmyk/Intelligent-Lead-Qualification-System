from app.ai.lead_scoring import calculate_score
from app.ai.lead_classifier import classify

class AIService:

    @staticmethod
    def score_lead(lead):

        score = calculate_score(lead)

        category = classify(score)

        insights = (
            f"Lead scored {score}/100. "
            f"Classified as {category}."
        )

        return {
            "score": score,
            "category": category,
            "insights": insights
        }