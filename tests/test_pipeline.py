from src.services.normalization_service import normalize_tests
from src.services.summary_service import generate_summary

def test_pipeline_on_sample():
    raw = ["Hemglobin 10.2 g/dL (Low)", "WBC 11200 /uL (Hgh)"]
    ocr_result = {"tests_raw": raw, "confidence": 0.8}
    norm_result = normalize_tests(ocr_result["tests_raw"])
    assert norm_result["normalization_confidence"] > 0.7
    summary = generate_summary(norm_result["tests"])
    assert "hemoglobin" in summary["summary"].lower()