from openai import OpenAI, AsyncOpenAI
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

def generate_call(input):
    return asyncio.run(ask_groq(input))