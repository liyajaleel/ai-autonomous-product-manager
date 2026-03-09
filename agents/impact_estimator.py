def estimate_impact(features):

    impact_scores = {}

    score = 10

    for feature in features:

        impact_scores[feature] = score

        score -= 1

        if score < 5:
            score = 5

    return impact_scores