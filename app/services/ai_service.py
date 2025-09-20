import os
import json
from google.adk.models import Gemini
from google.adk.models.llm_response import LlmResponse

# The genai.configure line is no longer needed and should be deleted.


class AIService:
    def __init__(self, prompts_dir: str = "prompts/"):
        self.prompts_dir = prompts_dir
        # This model will automatically find and use the GOOGLE_API_KEY from your .env file
        self.model = Gemini(model_name="gemini-1.5-pro-latest")

    def load_prompt(self, prompt_name: str) -> str:
        with open(os.path.join(self.prompts_dir, prompt_name), "r") as f:
            return f.read()

    def _generate_json_response(self, formatted_prompt: str) -> dict:
        try:
            response: LlmResponse = self.model.generate_content(
                formatted_prompt,
                generation_config={"response_mime_type": "application/json"},
            )
            return json.loads(response.text)
        except Exception as e:
            print(f"Error generating or parsing JSON response from AI: {e}")
            return {"error": str(e)}

    def get_triage_analysis(self, chat_history: str) -> dict:
        prompt = self.load_prompt("triage_symptom_analysis.txt")
        return self._generate_json_response(prompt.format(chat_history=chat_history))

    def get_consultation_summary(self, transcript: str) -> dict:
        prompt = self.load_prompt("clinical_summary.txt")
        return self._generate_json_response(prompt.format(transcript=transcript))
