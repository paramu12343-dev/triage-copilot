from fastapi import APIRouter

from models.schemas import PatientInput
from services.llm_service import get_triage_response
from services.safety_guardrails import detect_high_risk
from utils.logger import logger

router = APIRouter()


@router.post("/triage")
def triage(patient: PatientInput):

    logger.info(
        f"Incoming Message='{patient.message}' | "
        f"QuestionCount={patient.question_count}"
    )

    risk_result = detect_high_risk(
        patient.message
    )

    logger.info(
        f"Risk Signal={risk_result}"
    )

    llm_response = get_triage_response(
        message=patient.message,
        summary=patient.summary,
        question_count=patient.question_count
    )

    logger.info(
        f"Status='{llm_response.get('status')}' | "
        f"CareLevel='{llm_response.get('care_level')}'"
    )

    logger.info(
        f"Bot Reply='{llm_response.get('reply')}'"
    )

    logger.info(
        f"Reasoning='{llm_response.get('reasoning')}'"
    )

    if llm_response.get("care_level") == "EMERGENCY":
        logger.warning(
            f"EMERGENCY CASE DETECTED | "
            f"Message='{patient.message}'"
        )

    return {
        "risk_signal": risk_result,
        "triage": llm_response
    }