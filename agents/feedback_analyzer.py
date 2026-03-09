def analyze_feedback(reviews):

    complaints = []
    feature_requests = []

    for review in reviews:

        text = review.lower()

        if "crash" in text or "slow" in text or "bug" in text:
            complaints.append(review)

        if "add" in text or "please" in text or "feature" in text:
            feature_requests.append(review)

    return {
        "complaints": complaints,
        "feature_requests": feature_requests
    }