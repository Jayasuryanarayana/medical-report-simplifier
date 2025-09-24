from fastapi import FastAPI, UploadFile, File
from src.services.ocr_service import ocr_extract
from src.services.normalisation_service import normalize_tests
from src.services.summary_service import generate_summary
from src.services.guardrails import check_guardrails

app = FastAPI()

@app.post("/process_report/")
async def process_report(file: UploadFile = File(...)):
    ocr_result = ocr_extract(file.file)
    norm_result = normalize_tests(ocr_result["tests_raw"])
    guardrail = check_guardrails(ocr_result["tests_raw"], norm_result["tests"], norm_result["normalization_confidence"])
    if guardrail["status"] != "ok":
        return guardrail
    summary = generate_summary(norm_result["tests"])
    return {
        "tests": norm_result["tests"],
        "summary": summary["summary"],
        "status": "ok"
    }