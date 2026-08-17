from ollama import AsyncClient

class OllamaClient:

    def __init__(self, model: str = "qwen3.5:2b"):
        self.model = model
        self.client = AsyncClient()

    async def generate(self, prompt: str) -> str:
        response = await self.client.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            think=False,             # skips hidden reasoning tokens - faster response, but less accurate
            options={                # Ollama to generate up to 200 tokens in the response. It’s a way to control output length and performance
                "num_predict": 200
            }
        )

        print(f"-----------------------------------------")
        print(f"Ollama RESPONSE: {response['message']['content']}")

        return response["message"]["content"]