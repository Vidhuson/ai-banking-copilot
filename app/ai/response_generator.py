from app.ai.ollama_client import OllamaClient


class ResponseGenerator:

    def __init__(self):
        self.client = OllamaClient()

    async def generate(self, user_message: str, data: dict) -> str:

        prompt = f"""
You are a helpful retail banking AI copilot.

Generate a clear, concise, professional response to the user's request
using ONLY the information provided in the backend data.

Do not invent or assume any information.
Do not expose JSON, API details, internal system details, or technical information.
Do not mention the intent classification.
Present the information naturally for a banking customer.

USER REQUEST:
{user_message}

BACKEND DATA:
{data}

Return ONLY the final customer-facing response.
"""

        response_message = await self.client.generate(prompt)

        return response_message
