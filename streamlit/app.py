import asyncio

import httpx
import streamlit as st


API_URL = "http://127.0.0.1:8000/api/v1/chat"


st.set_page_config(
    page_title="AI Banking Operations Copilot",
    page_icon="🏦"
)

st.title("🏦 AI Banking Operations Copilot")
st.write("Perform banking operations using natural language.")


message = st.text_input(
    "Enter your request",
    placeholder="What's my account balance?"
)


async def call_api(message: str):

    async with httpx.AsyncClient() as client:

        response = await client.post(
            API_URL,
            json={
                "message": message
            }, timeout=90
        )

        response.raise_for_status()

        return response.json()

if st.button("Ask"):

    if not message.strip():
        st.warning("Please enter a request.")

    else:
        try:
            result = asyncio.run(call_api(message))

            if result.get("success"):
                st.markdown(result["response"])
            else:
                st.error(f"Error: {result.get('message')}")

        except httpx.HTTPError as error:
            st.error(f"API error: {error}")