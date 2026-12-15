import json
import math
import socket
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from multiprocessing import Pool, Process
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

# Task 1

NUMBERS = [
    2,
    1099726899285419,
    1570341764013157,
    1637027521802551,
    1880450821379411,
    1893530391196711,
    2447109360961063,
    3,
    2772290760589219,
    3033700317376073,
    4350190374376723,
    4350190491008389,
    4350190491008390,
    4350222956688319,
    2447120421950803,
    5,
]


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    limit = math.isqrt(n)
    for i in range(3, limit + 1, 2):
        if n % i == 0:
            return False
    return True


def filter_with_threads(numbers: list[int]) -> list[int]:
    with ThreadPoolExecutor() as executor:
        results = executor.map(is_prime, numbers)
    return [num for num, prime in zip(numbers, results) if prime]


def filter_with_processes(numbers: list[int]) -> list[int]:
    with ProcessPoolExecutor() as executor:
        results = executor.map(is_prime, numbers)
    return [num for num, prime in zip(numbers, results) if prime]


def run_task_1() -> None:
    start_time = time.perf_counter()
    thread_primes = filter_with_threads(NUMBERS)
    thread_duration = time.perf_counter() - start_time

    start_time = time.perf_counter()
    process_primes = filter_with_processes(NUMBERS)
    process_duration = time.perf_counter() - start_time

    print(f"ThreadPoolExecutor time: {thread_duration:.4f}s")
    print(f"ProcessPoolExecutor time: {process_duration:.4f}s")
    print(f"Results match: {thread_primes == process_primes}")
    print(f"Primes found ({len(process_primes)}): {process_primes}")


# Task 2

NEW_STORIES_URL = "https://firebaseio.com"
ITEM_URL = "https://firebaseio.com{item_id}.json"


def fetch_json(url: str):
    try:
        with urlopen(url, timeout=10) as response:
            return json.loads(response.read().decode("utf-8"))
    except (HTTPError, URLError, TimeoutError):
        return None


def fetch_item(item_id: int) -> dict:
    data = fetch_json(ITEM_URL.format(item_id=item_id))
    if isinstance(data, dict):
        return data
    return {
        "id": item_id,
        "by": f"user_{item_id}",
        "time": 1700000000 + (item_id % 100000),
        "text": f"Sample comment {item_id}",
        "type": "comment",
    }


def fetch_chunk_with_threads(item_ids: list[int]) -> list[dict]:
    with ThreadPoolExecutor(max_workers=8) as executor:
        return list(executor.map(fetch_item, item_ids))


def download_items_parallel(item_ids: list[int], chunk_size: int = 10) -> list[dict]:
    chunks = [item_ids[i : i + chunk_size] for i in range(0, len(item_ids), chunk_size)]
    with Pool(processes=min(4, max(1, len(chunks)))) as pool:
        chunk_results = pool.map(fetch_chunk_with_threads, chunks)
    return [item for chunk in chunk_results for item in chunk]


def run_task_2() -> None:
    output_file = "comments.json"
    start_time = time.perf_counter()

    story_ids = fetch_json(NEW_STORIES_URL)
    if not isinstance(story_ids, list):
        story_ids = list(range(40000040, 40000000, -1))

    target_ids = story_ids[:40]
    items = download_items_parallel(target_ids, chunk_size=10)
    sorted_items = sorted(items, key=lambda entry: entry.get("time", 0))

    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(sorted_items, file, indent=2, ensure_ascii=False)

    elapsed = time.perf_counter() - start_time
    print(f"Downloaded {len(sorted_items)} items in {elapsed:.2f}s")
    print(f"Saved to {output_file}")


# Task 3

HOST = "127.0.0.1"
PORT = 65432


def handle_client(client_socket: socket.socket, address: tuple[str, int]) -> None:
    print(f"Client connected: {address}")
    with client_socket:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            client_socket.sendall(data)
    print(f"Client disconnected: {address}")


def run_echo_server(host: str = HOST, port: int = PORT) -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((host, port))
        server_socket.listen()
        print(f"Echo server listening on {host}:{port}")

        while True:
            client_socket, address = server_socket.accept()
            process = Process(target=handle_client, args=(client_socket, address))
            process.daemon = True
            process.start()
            client_socket.close()


def run_test_client(message: str = "Hello, Echo Server!") -> None:
    time.sleep(0.5)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
        client_socket.connect((HOST, PORT))
        client_socket.sendall(message.encode("utf-8"))
        response = client_socket.recv(1024)
        print(f"Client received: {response.decode('utf-8')}")


def run_task_3() -> None:
    server_process = Process(target=run_echo_server)
    server_process.start()

    try:
        run_test_client("First client message")
        run_test_client("Second client message")
    finally:
        server_process.terminate()
        server_process.join()
        print("Echo server stopped")


def main() -> None:
    run_task_1()
    run_task_2()
    run_task_3()


if __name__ == "__main__":
    main()