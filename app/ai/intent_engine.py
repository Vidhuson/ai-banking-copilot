from enum import Enum

from pydantic import BaseModel

from app.ai.ollama_client import OllamaClient


class BankingIntent(str, Enum):
    GET_PROFILE = "GET_PROFILE"
    GET_ACCOUNT_DETAILS = "GET_ACCOUNT_DETAILS"
    GET_STATEMENTS = "GET_STATEMENTS"
    DEPOSIT = "DEPOSIT"
    UPDATE_PROFILE = "UPDATE_PROFILE"
    UNSUPPORTED_OPERATION = "UNSUPPORTED_OPERATION"


class AICommand(BaseModel):
    # LLM response structure
    intent: BankingIntent

    account_number: str | None = None
    amount: float | None = None
    currency: str | None = None

    phone_number: str | None = None
    address: str | None = None


class IntentEngine:

    def __init__(self):
        self.client = OllamaClient()

    async def detect(self, message: str) -> AICommand:

        prompt = f"""
You are a banking intent classifier for a retail banking AI copilot.

Your ONLY job is to:
1. Identify the user's intent.
2. Extract relevant information explicitly provided by the user.
3. Return the result as valid JSON.

You MUST NOT execute any banking operation.
You MUST NOT invent information.

VALID INTENT VALUES:

"GET_PROFILE"
"GET_ACCOUNT_DETAILS"
"GET_STATEMENTS"
"DEPOSIT"
"UPDATE_PROFILE"
"UNSUPPORTED_OPERATION"


INTENT DEFINITIONS:

GET_PROFILE:
Retrieve the customer's personal/profile information.

GET_ACCOUNT_DETAILS:
Retrieve the customer's bank account details.

GET_STATEMENTS:
Retrieve account statements or transaction history.

DEPOSIT:
Deposit money into a bank account.
Extract the amount, currency, and account number when explicitly provided.

UPDATE_PROFILE:
Update supported customer profile information.
Currently supported fields:
- phone number
- address
Extract the phone number and/or address when explicitly provided.

UNSUPPORTED_OPERATION:
Any operation not explicitly supported above, including:
- withdrawal
- fund transfer
- sending money/funds
- loans
- debit card operations
- fixed deposits
- investments
- any other unsupported banking operation.


ENTITY RULES:

account_number: string or null
amount: number or null
currency: string or null
phone_number: string or null
address: string or null

Extract entities only when explicitly provided.
Never invent or assume entity values.

For DEPOSIT:
Extract account_number, amount, and currency when provided.

For UPDATE_PROFILE:
Extract phone_number and address when provided.

For all other intents:
Return irrelevant entity fields as null.

For UNSUPPORTED_OPERATION:
Return all entity fields as null.


OUTPUT RULES:

- Return ONLY valid JSON.
- Do not return markdown or explanations.
- Use only the six valid intent values.
- If the request does not clearly match a supported intent,
  use UNSUPPORTED_OPERATION.
- Never classify an unsupported operation as a supported operation.


EXPECTED JSON:

{{
  "intent": "GET_PROFILE | GET_ACCOUNT_DETAILS | GET_STATEMENTS | DEPOSIT | UPDATE_PROFILE | UNSUPPORTED_OPERATION",
  "account_number": null,
  "amount": null,
  "currency": null,
  "phone_number": null,
  "address": null
}}


USER REQUEST:
{message}
"""

        response = await self.client.generate(prompt)

        intentObj = AICommand.model_validate_json(response)

        print(f"-----------------------------------------")
        print(f"Intent detected: {intentObj}")

        return intentObj