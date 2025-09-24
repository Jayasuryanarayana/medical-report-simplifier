EXPLANATIONS = {
    "hemoglobin": {
        "low": "Low hemoglobin may relate to anemia.",
        "high": "High hemoglobin is less common and may need further evaluation."
    },
    "wbc": {
        "high": "High WBC can occur with infections.",
        "low": "Low WBC may relate to immune suppression."
    }
}

def generate_summary(normalized_tests):
    summary_parts = []
    explanations = []
    for test in normalized_tests:
        if test["status"] != "normal":
            summary_parts.append(f"{test['status'].capitalize()} {test['name']}")
            explanations.append(EXPLANATIONS.get(test["name"], {}).get(test["status"], ""))
    summary = " and ".join(summary_parts) + "." if summary_parts else "All results within normal range."
    return {"summary": summary, "explanations": explanations}