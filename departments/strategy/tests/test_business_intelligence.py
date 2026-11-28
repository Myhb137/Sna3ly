
import pytest

from app.engines.business_intelligence.analyzer import BusinessIntelligenceAnalyzer
from app.schemas.strategy import StrategyRequest
from app.schemas.business_intelligence import BusinessIntelligenceResponse


@pytest.mark.asyncio
async def test_business_intelligence_analysis():

    request = StrategyRequest(
        business_name="Medea Fitness",
        business_description=(
            "A modern fitness center in Medea offering bodybuilding, "
            "personal coaching, group training, and nutrition guidance."
        ),
        industry="Fitness and Wellness",
        location="Medea, Algeria",
        products_services=[
            "Monthly gym memberships",
            "Personal training",
            "Group fitness classes",
            "Nutrition coaching"
        ],
        target_audience=(
            "Men and women aged 18-35, including university students "
            "and young professionals."
        ),
        objectives=[
            "Increase monthly memberships by 25%",
            "Improve customer retention",
            "Increase local brand awareness"
        ],
        competitors=[
            "Local fitness centers",
            "Independent personal trainers"
        ],
        budget=50000,
        currency="DZD",
        historical_data=None,
        requested_analysis=["full_strategy"],
        language="en"
    )

    analyzer = BusinessIntelligenceAnalyzer()

    result = await analyzer.analyze(request)

    # 1. Validate response model
    assert isinstance(result, BusinessIntelligenceResponse)

    # 2. Validate text fields
    assert isinstance(result.business_model, str)
    assert isinstance(result.value_proposition, str)

    # 3. Validate evidence fields
    assert isinstance(result.verified_findings, list)
    assert isinstance(result.unverified_findings, list)

    # 4. Validate analytical fields
    assert isinstance(result.customer_segments, list)
    assert isinstance(result.strengths, list)
    assert isinstance(result.weaknesses, list)
    assert isinstance(result.opportunities, list)
    assert isinstance(result.threats, list)

    # 5. Validate strategic diagnosis fields
    assert isinstance(result.business_challenges, list)
    assert isinstance(result.growth_opportunities, list)

    # 6. Validate information quality fields
    assert isinstance(result.missing_information, list)
    assert isinstance(result.assumptions, list)

    # 7. Check that the engine produces meaningful findings
    assert result.business_model.strip()
    assert result.value_proposition.strip()
    assert len(result.verified_findings) > 0
    assert len(result.unverified_findings) > 0

    # 8. Display complete result
    print("\nBUSINESS INTELLIGENCE RESULT:")
    print(result.model_dump_json(indent=4))
