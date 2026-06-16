from commentary_generator import generate_commentary
from prompt_builder import build_summary
from recommendation_engine import generate_recommendations


def run_agent():
    """Run the AI commentary agent pipeline."""
    summary = build_summary()
    commentary = generate_commentary(summary)
    recommendations = generate_recommendations(summary)

    print("=== AI Commentary Agent ===")
    print(commentary)
    print("\n=== Recommendations ===")
    if recommendations:
        for recommendation in recommendations:
            print(f"- {recommendation}")
    else:
        print("No recommendation actions identified.")

    return {
        "summary": summary,
        "commentary": commentary,
        "recommendations": recommendations,
    }


if __name__ == "__main__":
    run_agent()
