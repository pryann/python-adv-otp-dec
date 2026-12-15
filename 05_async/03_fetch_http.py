import asyncio

import aiohttp


async def fetch_data(url):
    async with aiohttp.ClientSession() as session, session.get(url) as response:
        return await response.json()


async def main():
    urls = [
        "https://jsonplaceholder.typicode.com/posts/1",
        "https://jsonplaceholder.typicode.com/users/1",
        "https://jsonplaceholder.typicode.com/comments/1",
        "https://jsonplaceholder.typicode.com/todos/1",
    ]

    tasks = [fetch_data(url) for url in urls]
    responses = await asyncio.gather(*tasks)
    print(responses)


if __name__ == "__main__":
    asyncio.run(main())
