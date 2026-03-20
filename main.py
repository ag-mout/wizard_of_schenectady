import asyncio

from react import ask, create_context


async def main() -> None:
    ctx = create_context()
    question = "Who was Charles Proteus Steinmetz?"
    response = await ask(question, ctx=ctx)
    print(response)


if __name__ == "__main__":
    asyncio.run(main())
