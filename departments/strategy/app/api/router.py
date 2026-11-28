
from fastapi import APIRouter, HTTPException
from app.schemas.strategy import StrategyRequest
from app.engines.strategy_orchestrator.orchestrator import StrategyOrchestrator


router = APIRouter(
    prefix="/strategy",
    tags=["Strategy Department"]
)

brain = StrategyOrchestrator()


@router.post("/analyze")
async def analyze_business(request: StrategyRequest):
    try:
        result = await brain.analyze_request(request)

        return {
            "success": True,
            "department": "strategy_and_planning",
            "business_name": request.business_name,
            "analysis": result
        }

    except Exception as e:
        print(f"ERROR TYPE: {type(e).__name__}")
        print(f"ERROR MESSAGE: {e}")

        raise HTTPException(
            status_code=500,
            detail="Strategy analysis failed."
        ) from e
