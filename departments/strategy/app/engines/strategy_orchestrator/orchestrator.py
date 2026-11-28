
import json

from app.config import get_groq_client, GROQ_MODEL
from app.schemas.strategy import StrategyRequest
from app.prompts.strategy_brain import STRATEGY_BRAIN_SYSTEM_PROMPT

from app.engines.business_intelligence.analyzer import (
    BusinessIntelligenceAnalyzer,
)


class StrategyOrchestrator:

    def __init__(self):
        self.client = get_groq_client()
        self.model = GROQ_MODEL

        # Initialize internal engines
        self.business_intelligence = BusinessIntelligenceAnalyzer()

    async def analyze_request(
        self,
        request: StrategyRequest
    ) -> dict:

        business_context = request.model_dump()

        # STEP 1: Strategy Brain analysis
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=[
                {
                    "role": "system",
                    "content": STRATEGY_BRAIN_SYSTEM_PROMPT,
                },
                {
                    "role": "user",
                    "content": json.dumps(
                        business_context,
                        ensure_ascii=False,
                    ),
                },
            ],
            response_format={"type": "json_object"},
            temperature=0.3,
            max_completion_tokens=2000,
        )

        content = response.choices[0].message.content

        if not content:
            raise RuntimeError("Groq returned an empty response.")

        result = json.loads(content)

        # STEP 2: Validate Strategy Brain response
        required_fields = {
            "business_understanding",
            "business_type",
            "primary_objectives",
            "business_challenges",
            "missing_information",
            "assumptions",
            "execution_plan",
            "execution_reasoning",
            "priority",
        }

        if not isinstance(result, dict):
            raise ValueError("Strategy Brain must return a JSON object.")

        if not required_fields.issubset(result):
            missing_fields = required_fields - result.keys()
            raise ValueError(
                f"Incomplete Strategy Brain response. Missing: {missing_fields}"
            )

        plan = result["execution_plan"]

        if not isinstance(plan, dict):
            raise ValueError("Execution plan must be a JSON object.")

        # STEP 3: Enforce execution rules in Python

        # Business Intelligence is always required
        plan["business_intelligence"] = True

        # Marketing Analytics requires historical campaign data
        if not request.historical_data:
            plan["marketing_analytics"] = False

        # Optimization requires a budget AND supporting data
        if (
            request.budget is None
            or not request.historical_data
        ):
            plan["optimization"] = False

        # Strategy synthesis requires a strategy request
        if (
            "full_strategy" not in request.requested_analysis
            and "strategy" not in request.requested_analysis
        ):
            plan["strategy_orchestrator"] = False

        # STEP 4: Execute Business Intelligence
        if plan["business_intelligence"]:

            business_intelligence_result = (
                await self.business_intelligence.analyze(request)
            )

            result["business_intelligence_analysis"] = (
                business_intelligence_result.model_dump()
            )

        else:
            result["business_intelligence_analysis"] = None

        # STEP 5: Return complete department result
        return result
