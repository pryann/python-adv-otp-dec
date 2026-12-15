import asyncio


async def get_http_request():
    print("http GET request start")
    await asyncio.sleep(1)
    print("http GET request end")
    return "data from server"


async def post_http_request(data):
    print("http POST request start")
    await asyncio.sleep(3)
    print("http POST request end")
    return f"data: {data}"


async def main():
    # wait the first, then wait for the second. DO NOT DO THIS!!!
    # get = await get_http_request()
    # post = await post_http_request("data")
    get = asyncio.create_task(get_http_request())
    post = asyncio.create_task(post_http_request("data"))
    # wait only for the first result, DO NOT DO THIS!!!
    # await get, post
    # this is OK!
    # await get
    # await post
    # print(f"Get : {get.result()}, post: {post.result()}")
    # this is better
    get_result, post_result = await asyncio.gather(get, post)
    print(f"Get  result: {get_result},  post result: {post_result}")


if __name__ == "__main__":
    print("Main start")
    asyncio.run(main())
    print("Main  end")
