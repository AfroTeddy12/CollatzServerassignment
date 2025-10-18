# HTTP/1.0 Collatz Server & Client (Assignment 2)

This project implements a non‑persistent HTTP/1.0 server and a matching client.

- **Server:** `127.0.0.1:8082` responds to `GET /NUMBER HTTP/1.0` with an HTML page containing the Collatz sequence in `<p>...</p>`. It simulates processing time by sleeping `0.1 × sequence_length` seconds.
- **Client:** Sends requests for the required list of numbers, prints the exact request, the `<p>` contents from the response, per‑request timestamps and delays, and the **average delay** at the end.

## How to Run
1. **Start the server** (in a first terminal):
   ```bash
   python3 server.py
   ```

2. **Run the client** (in a second terminal):
   ```bash
   python3 client.py
   ```

3. **Browser tests (screenshots):**
   Visit each of the following in your browser while the server is running:

   - http://127.0.0.1:8082/3148
   - http://127.0.0.1:8082/3744
   - http://127.0.0.1:8082/1237
   - http://127.0.0.1:8082/112
   - http://127.0.0.1:8082/56
   - http://127.0.0.1:8082/12328
   - http://127.0.0.1:8082/99
   - http://127.0.0.1:8082/104
   - http://127.0.0.1:8082/9999

   And one invalid request for proof, e.g.:
   - http://127.0.0.1:8082/
   - http://127.0.0.1:8082/hello

   Take screenshots of the browser’s **rendered** result (not the HTML source).

## Expected Client Output
For each number, you will see:
```
GET /<N> HTTP/1.0
Host: 127.0.0.1:8082

[...collatz sequence...]
delay for request <N>  is X.XXXXXX seconds

Number: <N>, Sent: 2025-10-17 12:00:00.000, Received: 2025-10-17 12:00:01.234, Delay: 1234 ms
```

And at the end:
```
average delay is Y.YYYYYY seconds
```


