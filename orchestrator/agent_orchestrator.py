from agents.feedback_analyzer import analyze_feedback
from agents.feature_planner import plan_features
from agents.impact_estimator import estimate_impact
from agents.roadmap_planner import generate_roadmap


def run_agents(reviews):

    feedback_analysis = analyze_feedback(reviews)

    features = plan_features(feedback_analysis)

    impact = estimate_impact(features)

    roadmap = generate_roadmap(impact)

    return {
        "feedback": feedback_analysis,
        "features": features,
        "impact": impact,
        "roadmap": roadmap
    }