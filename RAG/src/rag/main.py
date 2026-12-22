import asyncio
import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

class ChatService:
    def __init__(self):
        api_key = os.environ["OPENROUTER"]
        self.client = AsyncOpenAI(
        api_key = api_key,
        base_url = "https://openrouter.ai/api/v1")

    async def ask(self, question:str) -> str:
        response = await self.client.chat.completions.create(
            model= 'nvidia/nemotron-3.5-super-vl:free',
            messages=[{
                "role": "user",
                "content": question
            }]
        )

        return response.choices[0].message.content

async def main():
    chatservice = ChatService()
    query = input("Query:")
    answer = await chatservice.ask(query)

    print(answer)

if __name__ == "__main__":
    asyncio.run(main())