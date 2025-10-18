import socket
from datetime import datetime
import re
import statistics

HOST = "127.0.0.1"
PORT = 8082

# Numbers per spec
NUMBERS = [3148, 3744, 1237, 112, 56, 12328, 99, 104, 9999]

def ts():
    # Format like "YYYY-MM-DD HH:mm:ss.mmm"
    now = datetime.now()
    return now.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3], now

def send_request(n: int):
    req_lines = [
        f"GET /{n} HTTP/1.0",
        f"Host: {HOST}:{PORT}",
        "",
        ""
    ]
    raw = "\r\n".join(req_lines).encode("utf-8")

    # Print the exact request
    print(f"GET /{n} HTTP/1.0")
    print(f"Host: {HOST}:{PORT}\n")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        s.sendall(raw)
        sent_str, sent_dt = ts()

        # Receive until close
        chunks = []
        while True:
            buf = s.recv(4096)
            if not buf:
                break
            chunks.append(buf)
        received_str, received_dt = ts()

    data = b"".join(chunks).decode("utf-8", errors="replace")

    # Parse <p>...</p> content
    m = re.search(r"<p>\s*(.*?)\s*</p>", data, flags=re.S | re.I)
    paragraph = m.group(1).strip() if m else "(no <p>...</p> found)"

    delay_s = (received_dt - sent_dt).total_seconds()

    #print the text inside <p></p> and a timing line
    print(paragraph)
    print(f"delay for request {n}  is {delay_s:.6f} seconds\n")

    #print a more detailed timestamp line
    print(f"Number: {n}, Sent: {sent_str}, Received: {received_str}, Delay: {int(delay_s*1000)} ms\n")
    return delay_s

def main():
    delays = []
    for n in NUMBERS:
        delay = send_request(n)
        delays.append(delay)
    avg = statistics.mean(delays) if delays else 0.0
    print(f"average delay is {avg} seconds")

if __name__ == "__main__":
    main()
