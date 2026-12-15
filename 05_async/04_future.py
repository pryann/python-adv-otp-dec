import asyncio


async def main():
    loop = asyncio.get_running_loop()
    future = loop.create_future()

    # simulation
    loop.call_later(2, future.set_result, "value")

    result = await future
    print(result)


if __name__ == "__main__":
    asyncio.run(main())
