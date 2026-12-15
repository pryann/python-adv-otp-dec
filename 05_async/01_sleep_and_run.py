import asyncio


async def get_http_request():
    print("http GET request start")
    await asyncio.sleep(2)
    print("http GET request end")
    return "data from server"


async def main():
    result = await get_http_request()
    print(f"Get result: {result}")


if __name__ == "__main__":
    print("Main start")
    asyncio.run(main())
    print("Main  end")
