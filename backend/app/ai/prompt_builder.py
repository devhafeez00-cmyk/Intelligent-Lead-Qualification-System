def build_prompt(lead):

    return f"""
You are an expert sales qualification specialist.

Evaluate this lead:

Name: {lead.name}
Company: {lead.company}
Budget: {lead.budget}

Return:

1. Score from 0-100
2. Category (Hot, Warm, Cold)
3. Reasoning
"""