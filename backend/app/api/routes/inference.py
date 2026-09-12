from fastapi import APIRouter
from ...models.schemas import TranslationRequest, TranslationResponse, FeedbackRequest, FeedbackResponse
from ...core.translator import engine
from ...repository.review_repo import review_repo

router = APIRouter(prefix="/v1", tags=["Inference & Translation"])

@router.post("/translate", response_model=TranslationResponse)
def translate(req: TranslationRequest):
    return engine.translate(
        text=req.text,
        source_lang=req.source_lang,
        target_lang=req.target_lang,
        num_beams=req.num_beams
    )

@router.post("/feedback", response_model=FeedbackResponse)
def feedback(req: FeedbackRequest):
    return FeedbackResponse(**review_repo.save_feedback(req.model_dump()))
