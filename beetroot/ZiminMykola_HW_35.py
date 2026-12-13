import threading
import requests
import socket
import json
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

class Counter(threading.Thread):
    counter = 0
    rounds = 100000
    
    def run(self):
        for _ in range(self.rounds):
            Counter.counter += 1

c1 = Counter()
c2 = Counter()

c1.start()
c2.start()

c1.join()
c2.join()

print(Counter.counter)

# Task 2

# HOST = '127.0.0.1'  # Standard loop-back interface address (localhost)
# PORT = 65432        # Port to listen on (non-privileged ports are > 1023)

# def handle_client(conn, addr):
#     print(f"[NEW CONNECTION] {addr} connected. Thread: {threading.current_thread().name}")
#     with conn:
#         while True:
#             data = conn.recv(1024)
#             if not data:
#                 break
#             print(f"[{addr}] sent: {data.decode('utf-8', errors='replace').strip()}")
#             conn.sendall(data)
#     print(f"[DISCONNECTED] {addr} disconnected.")


# def start_server():
#     with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
#         server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
#         server_socket.bind((HOST, PORT))
#         server_socket.listen()
#         print(f"TCP echo server is running on {HOST}:{PORT}...")

#         while True:
#             conn, addr = server_socket.accept()
#             thread = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
#             thread.start()
#             print(f"[ACTIVE CONNECTIONS] {threading.active_count() - 1}")
            
# start_server()

# Task 3

URL = "https://api.pushshift.io/reddit/comment/search/"
SUBREDDIT = "python"

THREADS = 10
BATCH_SIZE = 500


def get_month_ranges():
    """Creates monthly time intervals from 2005 until now."""
    start = datetime(2005, 1, 1, tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)

    ranges = []

    while start < now:
        if start.month == 12:
            end = datetime(start.year + 1, 1, 1, tzinfo=timezone.utc)
        else:
            end = datetime(start.year, start.month + 1, 1,
                           tzinfo=timezone.utc)

        if end > now:
            end = now

        ranges.append((
            int(start.timestamp()),
            int(end.timestamp())
        ))

        start = end

    return ranges


def fetch_comments(time_range):
    """Downloads comments for one time interval."""
    after, before = time_range
    comments = []

    while True:
        params = {
            "subreddit": SUBREDDIT,
            "after": after,
            "before": before,
            "size": BATCH_SIZE,
            "sort": "asc",
            "sort_type": "created_utc"
        }

        response = requests.get(URL, params=params, timeout=30)
        response.raise_for_status()

        data = response.json().get("data", [])

        if not data:
            break

        comments.extend(data)

        if len(data) < BATCH_SIZE:
            break

        last_timestamp = max(
            comment["created_utc"] for comment in data
        )

        if last_timestamp <= after:
            break

        after = last_timestamp

    return comments


def main():
    time_ranges = get_month_ranges()
    all_comments = []

    print(f"Downloading comments from r/{SUBREDDIT}...")

    with ThreadPoolExecutor(max_workers=THREADS) as executor:
        futures = [
            executor.submit(fetch_comments, time_range)
            for time_range in time_ranges
        ]

        for future in as_completed(futures):
            try:
                comments = future.result()
                all_comments.extend(comments)
                print(f"Downloaded: {len(comments)} comments")
            except Exception as error:
                print(f"Request failed: {error}")

    # Remove duplicates by comment ID
    unique_comments = {
        comment["id"]: comment
        for comment in all_comments
        if "id" in comment
    }

    # Sort comments chronologically
    sorted_comments = sorted(
        unique_comments.values(),
        key=lambda comment: comment["created_utc"]
    )

    # Save comments to JSON
    with open("reddit_comments.json", "w", encoding="utf-8") as file:
        json.dump(
            sorted_comments,
            file,
            ensure_ascii=False,
            indent=4
        )

    print(f"\nTotal comments saved: {len(sorted_comments)}")
    print("Saved to reddit_comments.json")

main()