from pydantic import BaseModel


class BusinessIntelligenceResponse(BaseModel):
    business_model: str
    value_proposition: str

    verified_findings: list[str]
    unverified_findings: list[str]

    customer_segments: list[dict]
    strengths: list[str]
    weaknesses: list[str]
    opportunities: list[str]
    threats: list[str]

    business_challenges: list[str]
    growth_opportunities: list[dict]
    missing_information: list[dict]
    assumptions: list[str]