
import json

from app.config import get_groq_client, GROQ_MODEL
from app.schemas.strategy import StrategyRequest
from app.prompts.strategy_brain import STRATEGY_BRAIN_SYSTEM_PROMPT


class StrategyOrchestrator:

    def __init__(self):
        self.client = get_groq_client()
        self.model = GROQ_MODEL

    async def analyze_request(
        self,
        request: StrategyRequest
    ) -> dict:

        business_context = request.model_dump()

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

        if not required_fields.issubset(result):
            raise ValueError("Incomplete strategy brain response.")

        plan = result["execution_plan"]

        plan["business_intelligence"] = True

        if not request.historical_data:
            plan["marketing_analytics"] = False

        if request.budget is None:
            plan["optimization"] = False

        if (
            "full_strategy" not in request.requested_analysis
            and "strategy" not in request.requested_analysis
        ):
            plan["strategy_orchestrator"] = False

        return result
