def generate_roadmap(impact_analysis):

    roadmap = {
        "Short Term (0-3 months)": [],
        "Mid Term (3-6 months)": [],
        "Long Term (6-12 months)": []
    }

    features = list(impact_analysis.keys())

    for i, feature in enumerate(features):

        if i < 2:
            roadmap["Short Term (0-3 months)"].append(feature)

        elif i < 4:
            roadmap["Mid Term (3-6 months)"].append(feature)

        else:
            roadmap["Long Term (6-12 months)"].append(feature)

    return roadmap