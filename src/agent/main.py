from agent.commentary_generator import generate_commentary
from agent.prompt_builder import build_summary
from agent.recommendation_engine import generate_recommendations


def run_agent():

    summary = build_summary()

    commentary = generate_commentary(summary)

    recommendations = generate_recommendations(summary)

    return commentary, recommendations
