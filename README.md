# AI Autonomous Product Manager

## Overview

The **AI Autonomous Product Manager** is a system that simulates the role of a product manager using an automated agent-based workflow.
It analyzes user feedback, identifies product improvement opportunities, suggests new features, estimates their impact, and generates a structured product roadmap.

This system demonstrates how automated agents can assist product teams in making data-driven product decisions.

---

## Project Objective

The objective of this project is to build an intelligent system capable of:

* Analyzing user feedback
* Identifying common complaints and feature requests
* Suggesting product improvements
* Estimating the potential impact of new features
* Generating a prioritized product roadmap

---

## System Architecture

The system follows a **multi-agent pipeline architecture**:

User Feedback Data
↓
Feedback Analyzer Agent
↓
Feature Planning Agent
↓
Impact Estimator Agent
↓
Roadmap Planning Agent
↓
Product Strategy Output

An architecture diagram illustrating this workflow is included in the repository.

---

## Agents in the System

### 1. Feedback Analyzer Agent

Analyzes customer feedback to identify:

* Common complaints
* Feature requests
* Usability issues

### 2. Feature Planning Agent

Generates potential product features and improvements based on the analyzed feedback.

### 3. Impact Estimator Agent

Evaluates the potential impact of each feature and assigns an **impact score** based on its expected value.

### 4. Roadmap Planning Agent

Prioritizes features and generates a **product development roadmap** divided into short-term, mid-term, and long-term phases.

---

## Project Structure

```
AI_Autonomous_Product_Manager
│
├── agents
│   ├── feedback_analyzer.py
│   ├── feature_planner.py
│   ├── impact_estimator.py
│   └── roadmap_planner.py
│
├── orchestrator
│   └── agent_orchestrator.py
│
├── data
│   └── feedback.csv
│
├── architecture_diagram.png
├── Product_Analysis_Report.docx
├── app.py
├── requirements.txt
└── README.md
```

---

## Working Prototype

The system includes a **Streamlit-based web interface** that allows users to upload feedback data and generate product insights.

The interface displays:

* Feedback analysis
* Suggested product features
* Feature impact estimation
* Product roadmap timeline

---

## How to Run the Project

### 1. Install Dependencies

```
pip install -r requirements.txt
```

### 2. Run the Application

```
streamlit run app.py
```

### 3. Open in Browser

```
http://localhost:8501
```

Upload the provided **feedback.csv** file to analyze user feedback and generate product recommendations.

---

## Expected Outputs

The system produces the following outputs:

* Feature priority list
* Product improvement suggestions
* Impact score for each feature
* Product roadmap (short-term, mid-term, long-term)
* Strategic product recommendations

---

## Technologies Used

* Python
* Streamlit
* Pandas
* Agent-based workflow design

---

## Conclusion

The **AI Autonomous Product Manager** demonstrates how automated agents can analyze user feedback and generate strategic product insights.
This approach helps product teams prioritize development efforts and make informed product decisions.
