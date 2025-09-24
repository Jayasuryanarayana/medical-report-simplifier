from fuzzywuzzy import process
import re

CONTROLLED_VOCAB = {
    "hemoglobin": {"unit": "g/dL", "ref_range": {"low": 12.0, "high": 15.0}},
    "wbc": {"unit": "/uL", "ref_range": {"low": 4000, "high": 11000}},
}

def normalize_tests(tests_raw):
    normalized = []
    confidences = []
    for raw in tests_raw:
        name, value, unit, status = parse_test_line(raw)
        canonical_name, score = process.extractOne(name, CONTROLLED_VOCAB.keys())
        if score < 80:
            continue
        ref = CONTROLLED_VOCAB[canonical_name]
        normalized.append({
            "name": canonical_name,
            "value": float(value),
            "unit": unit,
            "status": status.lower(),
            "ref_range": ref["ref_range"]
        })
        confidences.append(score / 100)
    normalization_confidence = sum(confidences) / max(len(confidences), 1)
    return {"tests": normalized, "normalization_confidence": normalization_confidence}

def parse_test_line(line):
    m = re.match(r'(\w+)\s+([\d.]+)\s+(\S+)\s+\((\w+)\)', line, re.I)
    if m:
        return m.group(1), m.group(2), m.group(3), m.group(4)
    return "", 0, "", ""