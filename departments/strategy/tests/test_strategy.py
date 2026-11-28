
import asyncio

from app.config import get_groq_client, GROQ_MODEL


async def test_groq_connection():
    client = get_groq_client()

    try:
        response = await client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[
                {
                    "role": "system",
                    "content": "You are the AI brain of Sna3ly, an AI marketing intelligence platform."
                },
                {
                    "role": "user",
                    "content": "Reply with exactly: SNA3LY STRATEGY BRAIN ONLINE"
                }
            ],
            max_completion_tokens=150,
        )

        print("\nMODEL:", response.model)
        print("RESPONSE:", response.choices[0].message.content)

    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(test_groq_connection())
