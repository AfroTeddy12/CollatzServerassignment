import socket
import threading
import re
import time

HOST = "127.0.0.1"
PORT = 8082

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<p>
{content}
</p>
</html>
"""

def collatz_sequence(n: int):
    seq = [n]
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3*n + 1
        seq.append(n)
    return seq

def build_response_body(content: str) -> bytes:
    return HTML_TEMPLATE.format(content=content).encode("utf-8")

def build_http_response(body: bytes, status_line="HTTP/1.0 200 OK"):
    headers = [
        status_line,
        "Content-Type: text/html; charset=utf-8",
        f"Content-Length: {len(body)}",
        "Connection: close",
        "",  # empty line before body
        ""
    ]
    head = ("\r\n".join(headers)).encode("utf-8")
    return head + body

def parse_request(data: bytes):
    try:
        text = data.decode("utf-8", errors="replace")
    except Exception:
        return None, None

    # Expect first line: GET /NUMBER HTTP/1.0
    lines = text.split("\r\n")
    if not lines:
        return None, None
    request_line = lines[0].strip()
    m = re.match(r"^\s*GET\s+(/[^ ]*)\s+HTTP/1\.(?:0|1)\s*$", request_line)

    if not m:
        return None, None
    path = m.group(1)

    return request_line, path

def handle_client(conn: socket.socket, addr):
    try:
        conn.settimeout(5)
        chunks = []
        while True:
            buf = conn.recv(4096)
            if not buf:
                break
            chunks.append(buf)
            # Stop reading at end of headers
            if b"\r\n\r\n" in b"".join(chunks):
                break
        data = b"".join(chunks)

        request_line, path = parse_request(data)
        if not path:
            body = build_response_body("Invalid Request")
            resp = build_http_response(body, status_line="HTTP/1.0 400 Bad Request")
            conn.sendall(resp)
            return

        # Path expected: /NUMBER
        m = re.match(r"^/(\d+)$", path)
        if not m:
            body = build_response_body("Invalid Request")
            resp = build_http_response(body, status_line="HTTP/1.0 400 Bad Request")
            conn.sendall(resp)
            return

        n = int(m.group(1))
        seq = collatz_sequence(n)
        # Simulate processing delay
        time.sleep(0.1 * len(seq))

        content = "[" + " ".join(str(x) for x in seq) + "]"
        body = build_response_body(content)
        resp = build_http_response(body, status_line="HTTP/1.0 200 OK")
        conn.sendall(resp)
    except Exception as e:
        try:
            body = build_response_body("Invalid Request")
            resp = build_http_response(body, status_line="HTTP/1.0 500 Internal Server Error")
            conn.sendall(resp)
        except Exception:
            pass
    finally:
        try:
            conn.shutdown(socket.SHUT_RDWR)
        except Exception:
            pass
        conn.close()

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen(5)
        print(f"[*] HTTP/1.0 Collatz Server listening on http://{HOST}:{PORT}")
        print("[*] Press Ctrl+C to stop")
        while True:
            conn, addr = s.accept()
            t = threading.Thread(target=handle_client, args=(conn, addr), daemon=True)
            t.start()

if __name__ == "__main__":
    main()
