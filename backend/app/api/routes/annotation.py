from fastapi import APIRouter, Query
from ...models.schemas import (
    TaskResponse,
    SubmitAnnotationRequest,
    SubmitAnnotationResponse,
    SkipAnnotationRequest
)
from ...services.annotation_service import annotation_service

router = APIRouter(tags=["Data Annotation"])

@router.get("/config")
def get_config():
    return {
        "dialect_options": ["srinagariya", "tehriyali", "badhani", "nagpuriya", "salani", "dhasoliya"],
        "region_options": ["Pauri", "Srinagar", "Tehri", "Chamoli", "Rudraprayag", "Uttarkashi", "Dehradun", "Kotdwar"],
        "skip_reasons": ["unnatural_hindi", "ambiguous_meaning", "dialect_unfamiliar", "duplicate"]
    }

@router.get("/task", response_model=TaskResponse)
def get_task(annotator_id: str = Query(...), mode: str = Query("auto")):
    return annotation_service.get_task(annotator_id, mode)

@router.post("/submit", response_model=SubmitAnnotationResponse)
def submit(req: SubmitAnnotationRequest):
    res = annotation_service.submit_annotation(req)
    return SubmitAnnotationResponse(ok=True, item_id=req.item_id, warnings=res.get("warnings", []))

@router.post("/skip")
def skip(req: SkipAnnotationRequest):
    return annotation_service.skip_annotation(req)
