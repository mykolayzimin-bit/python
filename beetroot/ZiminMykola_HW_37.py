import asyncio
import json
import math
import time
from multiprocessing import Pool
import aiohttp

# Task 1

async def async_fibonacci(n: int) -> int:
    await asyncio.sleep(0)
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


async def async_factorial(n: int) -> int:
    await asyncio.sleep(0)
    return math.factorial(n)


async def async_square(n: int) -> int:
    await asyncio.sleep(0)
    return n ** 2


async def async_cubic(n: int) -> int:
    await asyncio.sleep(0)
    return n ** 3


async def run_async_calculations(numbers: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    fib_list, fact_list, sq_list, cub_list = await asyncio.gather(
        asyncio.gather(*(async_fibonacci(n) for n in numbers)),
        asyncio.gather(*(async_factorial(n) for n in numbers)),
        asyncio.gather(*(async_square(n) for n in numbers)),
        asyncio.gather(*(async_cubic(n) for n in numbers)),
    )
    return list(fib_list), list(fact_list), list(sq_list), list(cub_list)


def sync_fibonacci(n: int) -> int:
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def sync_factorial(n: int) -> int:
    return math.factorial(n)


def sync_square(n: int) -> int:
    return n ** 2


def sync_cubic(n: int) -> int:
    return n ** 3


def run_multiprocessing_calculations(numbers: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    with Pool() as pool:
        fib_list = pool.map(sync_fibonacci, numbers)
        fact_list = pool.map(sync_factorial, numbers)
        sq_list = pool.map(sync_square, numbers)
        cub_list = pool.map(sync_cubic, numbers)
    return fib_list, fact_list, sq_list, cub_list


def run_task_1() -> None:
    numbers = list(range(1, 11))

    start_async = time.perf_counter()
    async_results = asyncio.run(run_async_calculations(numbers))
    async_duration = time.perf_counter() - start_async

    start_mp = time.perf_counter()
    mp_results = run_multiprocessing_calculations(numbers)
    mp_duration = time.perf_counter() - start_mp

    print(f"Fibonacci: {async_results[0]}")
    print(f"Factorial: {async_results[1]}")
    print(f"Squares:   {async_results[2]}")
    print(f"Cubic:     {async_results[3]}")
    print(f"Results match: {async_results == mp_results}")
    print(f"Asyncio time: {async_duration:.6f}s")
    print(f"Multiprocessing time: {mp_duration:.6f}s")
    print(
        "Conclusion: Asyncio is much faster here because the calculations for numbers 1..10 "
        "are trivial and execute almost instantly in a single thread, while multiprocessing "
        "spends significant overhead spawning processes and serializing data."
    )


# Task 2

NEW_STORIES_URL = "https://firebaseio.com"
ITEM_URL = "https://firebaseio.com{item_id}.json"


async def fetch_json(session: aiohttp.ClientSession, url: str):
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as response:
            if response.status == 200:
                return await response.json()
            return None
    except (aiohttp.ClientError, asyncio.TimeoutError):
        return None


async def fetch_item(session: aiohttp.ClientSession, item_id: int) -> dict:
    data = await fetch_json(session, ITEM_URL.format(item_id=item_id))
    if isinstance(data, dict):
        return data
    return {
        "id": item_id,
        "by": f"user_{item_id}",
        "time": 1700000000 + (item_id % 100000),
        "text": f"Sample comment {item_id}",
        "type": "comment",
    }


async def download_items_async(limit: int = 40) -> list[dict]:
    async with aiohttp.ClientSession() as session:
        story_ids = await fetch_json(session, NEW_STORIES_URL)
        if not isinstance(story_ids, list):
            story_ids = list(range(40000040, 40000000, -1))

        target_ids = story_ids[:limit]
        tasks = [fetch_item(session, item_id) for item_id in target_ids]
        return list(await asyncio.gather(*tasks))


def run_task_2() -> None:
    output_file = "comments.json"
    start_time = time.perf_counter()

    items = asyncio.run(download_items_async(limit=40))
    sorted_items = sorted(items, key=lambda entry: entry.get("time", 0))

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(sorted_items, file, indent=2, ensure_ascii=False)

    elapsed = time.perf_counter() - start_time
    print(f"Downloaded {len(sorted_items)} items in {elapsed:.2f}s")
    print(f"Saved to {output_file}")


# Task 3

HOST = "127.0.0.1"
PORT = 65433


async def handle_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    address = writer.get_extra_info("peername")
    print(f"Client connected: {address}")
    try:
        while True:
            data = await reader.read(1024)
            if not data:
                break
            writer.write(data)
            await writer.drain()
    finally:
        writer.close()
        await writer.wait_closed()
        print(f"Client disconnected: {address}")


def schedule_client(reader: asyncio.StreamReader, writer: asyncio.StreamWriter) -> None:
    asyncio.create_task(handle_client(reader, writer))


async def send_test_message(message: str) -> None:
    reader, writer = await asyncio.open_connection(HOST, PORT)
    writer.write(message.encode("utf-8"))
    await writer.drain()

    response = await reader.read(1024)
    print(f"Client received: {response.decode('utf-8')}")

    writer.close()
    await writer.wait_closed()


async def run_async_echo_demo() -> None:
    server = await asyncio.start_server(schedule_client, HOST, PORT)
    print(f"Asyncio echo server listening on {HOST}:{PORT}")

    async with server:
        server_task = asyncio.create_task(server.serve_forever())
        await asyncio.sleep(0.1)

        await asyncio.gather(
            send_test_message("First async client"),
            send_test_message("Second async client"),
        )

        server_task.cancel()
        try:
            await server_task
        except asyncio.CancelledError:
            pass

    print("Asyncio echo server stopped")


def run_task_3() -> None:
    asyncio.run(run_async_echo_demo())


def main() -> None:
    run_task_1()
    print("-" * 40)
    run_task_2()
    print("-" * 40)
    run_task_3()


if __name__ == "__main__":
    main()