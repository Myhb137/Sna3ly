import json

from app.config import get_groq_client, GROQ_MODEL
from app.schemas.strategy import StrategyRequest
from app.schemas.business_intelligence import BusinessIntelligenceResponse
from app.prompts.business_intelligence import BUSINESS_INTELLIGENCE_SYSTEM_PROMPT 

class BusinessIntelligenceAnalyzer:
    def __init__(self):
        self.client = get_groq_client()
        self.model = GROQ_MODEL 
        
    async def analyze(self, request : StrategyRequest) -> BusinessIntelligenceResponse: 
        business_context = request.model_dump() 
        
        response = await self.client.chat.completions.create(
            model = self.model , 
            messages=[
                {
                    "role" : "system",
                    "content" : BUSINESS_INTELLIGENCE_SYSTEM_PROMPT
                },
                {
                    "role" : "user", 
                    "content" : json.dumps(business_context, ensure_ascii=False)                
                    }
            ],
            response_format={"type": "json_object"}, 
            temperature= 0.3, 
            max_completion_tokens=4000
        )
        
        content = response.choices[0].message.content
        if not content : 
            raise RuntimeError('an empty reponse') 
        results = json.loads(content)
        validated_results = BusinessIntelligenceResponse.model_validate(results)
        
        return validated_results
            