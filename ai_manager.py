import os
import random
from dotenv import load_dotenv

# Load env variables (API Keys)
load_dotenv()

class AIManager:
    def __init__(self):
        self.openai_key = os.getenv("OPENAI_API_KEY")
        self.gemini_key = os.getenv("GEMINI_API_KEY")
        self.provider = "MOCK" 
        
        if self.openai_key:
            import openai
            self.client = openai.OpenAI(api_key=self.openai_key)
            self.provider = "OPENAI"
            print("AI Manager: Conneted to OpenAI.")
        elif self.gemini_key:
             # Basic setup for Gemini if needed
             self.provider = "GEMINI"
             print("AI Manager: Connected to Gemini.")
        else:
            print("AI Manager: No API keys found. Running in MOCK mode.")

    def generate_rag_explanation(self, transaction, rule_violation):
        """
        Generates a compliance explanation based on the transaction and violation.
        """
        prompt = f"""
        You are an elite Compliance Officer AI (Aegis). 
        Analyze this flagged transaction:
        - Amount: {transaction.get('amount')} {transaction.get('currency')}
        - Location: {transaction.get('location')}
        - Violation: {rule_violation}

        Generate a concise (2 sentences max) professional explanation citing generic AML policies (e.g. 'Policy 42-B').
        Tone: Formal, authoritative, urgent.
        """

        if self.provider == "OPENAI":
            try:
                response = self.client.chat.completions.create(
                    model="gpt-3.5-turbo", # Use generic model for speed/cost
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=60
                )
                return response.choices[0].message.content.strip()
            except Exception as e:
                print(f"LLM Error: {e}")
                return self._mock_response(rule_violation)
        
        return self._mock_response(rule_violation)

    def _mock_response(self, violation):
        """Fallback mock response if no LLM or error."""
        pol_id = random.randint(100, 999)
        return f"AI Analysis (Fallback): Transaction trigger '{violation}' matches suspicious pattern logic. Refer to AML Policy 2024-{pol_id} for immediate freezing procedures."
