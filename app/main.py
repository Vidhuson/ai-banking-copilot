from fastapi import FastAPI
from pydantic import BaseModel

from app.ai.intent_engine import IntentEngine
from app.backend.node_client import NodeClient
from app.ai.response_generator import ResponseGenerator


class ChatRequest(BaseModel):
    message: str


app = FastAPI(
    title="AI Banking Operations Copilot",
    version="1.0.0"
)

intent_engine = IntentEngine()
node_client = NodeClient()
response_generator = ResponseGenerator()

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/api/v1/chat")
async def chat(request: ChatRequest):
    """
    Chat endpoint that classifies user messages into intents.
    """

    # Greet user
    if is_greeting(request.message):
        return {
            "success": True,
            "response": "Hello! How can I assist you with your banking needs today?"
        }

    try:
        # get User intent
        command = await intent_engine.detect(request.message)

        # Handle GET_PROFILE
        if command.intent.value == "GET_PROFILE":

            profile = await node_client.get_profile()

            response = await response_generator.generate(request.message, profile)

            return {
                "success": True,
                "response": response
            }   

        # Handle update profile details
        if command.intent.value == "UPDATE_PROFILE":

            profile = await node_client.update_profile(phone_number=command.phone_number, address=command.address)

            response = await response_generator.generate(request.message, profile)

            return {
                "success": True,
                "response": response
            }    

       # Handle GET_ACCOUNT_DETAILS
        if command.intent.value == "GET_ACCOUNT_DETAILS":

            accounts = await node_client.get_accounts()

            response = await response_generator.generate(request.message, accounts)

            return {
                "success": True,
                "response": response
            }     
        
        # Other intents are not integrated yet
        return {
            "success": False,
            "message": f"Sorry, I’m unable to process the {command.intent.value.replace('_', ' ').lower()} request at the moment. Please try another banking request"
        }

    except Exception as e:

        print(f"Error in chat processing: {e}")

        return {
            "success": False,
            "message": "An error occurred while processing your request. Please try again later."
        }

def is_greeting(message: str) -> bool:

    greetings = {
        "hi",
        "hello",
        "hey",
        "good morning",
        "good afternoon",
        "good evening",
    }

    return message.strip().lower() in greetings