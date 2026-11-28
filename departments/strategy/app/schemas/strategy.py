
from pydantic import BaseModel, Field
from typing import Optional


class StrategyRequest(BaseModel):
    business_name: str
    business_description: str
    industry: str
    location: str
    historical_data: Optional[dict] = None
    products_services: list[str] = Field(default_factory=list)
    target_audience: str = ""
    objectives: list[str] = Field(default_factory=list)

    budget: Optional[float] = None
    currency: str = "DZD"

    competitors: list[str] = Field(default_factory=list)

    requested_analysis: list[str] = Field(
        default_factory=lambda: ["full_strategy"]
    )

    language: str = "en"


class StrategyResponse(BaseModel):
    status: str
    business_profile: dict
    analysis_plan: dict
    available_information: dict
    warnings: list[str] = Field(default_factory=list)
