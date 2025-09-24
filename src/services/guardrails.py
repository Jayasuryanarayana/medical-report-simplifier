from .normalisation_service import parse_test_line

def check_guardrails(input_tests, normalized_tests, normalization_confidence, threshold=0.7):
    input_names = {parse_test_line(line)[0].lower() for line in input_tests}
    for test in normalized_tests:
        if test["name"].lower() not in input_names:
            return {"status": "unprocessed", "reason": "hallucinated tests not present in input"}
    if normalization_confidence < threshold:
        return {"status": "unprocessed", "reason": "low normalization confidence"}
    return {"status": "ok"}