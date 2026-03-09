def plan_features(feedback_analysis):

    complaints = feedback_analysis["complaints"]
    feature_requests = feedback_analysis["feature_requests"]

    features = []

    if complaints:
        features.append("Improve application performance")

    if feature_requests:
        features.append("Add requested user features")

    features.extend([
        "Dark mode support",
        "Improved search functionality",
        "Notification system upgrade",
        "Data export feature"
    ])

    return features