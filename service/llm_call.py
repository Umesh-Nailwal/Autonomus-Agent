from openai import AsyncOpenAI
from service.memory import add_history, get_history, History
import asyncio
import os

async def ask_groq(input):
    client = AsyncOpenAI(
        api_key=os.environ.get("GROQ_API_KEY"),
        base_url="https://api.groq.com/openai/v1",
    )
    response = await client.responses.create(
        input= input,
        model="openai/gpt-oss-20b",
    )
    return  response.output_text

def generate_call(user_id,role,input):
    add_history(user_id,role, input)
    prompt = get_history(user_id)

    return asyncio.run(ask_groq(input))