import asyncio
import math
import time
from multiprocessing import Pool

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


async def run_async(numbers: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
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


def run_multiprocessing(numbers: list[int]) -> tuple[list[int], list[int], list[int], list[int]]:
    with Pool() as pool:
        fib_list = pool.map(sync_fibonacci, numbers)
        fact_list = pool.map(sync_factorial, numbers)
        sq_list = pool.map(sync_square, numbers)
        cub_list = pool.map(sync_cubic, numbers)
    return fib_list, fact_list, sq_list, cub_list


def main() -> None:
    numbers = list(range(1, 11))

    start_async = time.perf_counter()
    async_results = asyncio.run(run_async(numbers))
    async_duration = time.perf_counter() - start_async

    start_mp = time.perf_counter()
    mp_results = run_multiprocessing(numbers)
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


if __name__ == "__main__":
    main()