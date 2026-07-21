An Apache-style access log is in the container at /app/access.log. Read it and produce a small JSON summary report that another program can check automatically.

Write your report to the absolute path /app/report.json. It must be a single JSON object encoded in UTF-8 with exactly these three keys:

- "total_requests": integer — the number of non-empty request lines in the log.
- "unique_ips": integer — the count of distinct client IP addresses, where the client IP is the first whitespace-separated field on each line.
- "top_path": string — the request path that appears most often, taken from the request target inside the quoted HTTP request (for example /index.html).

Your submission is correct when all of the following hold:

1. /app/report.json exists and contains a valid JSON object.
2. The object has exactly the keys total_requests, unique_ips, and top_path — no more and no fewer.
3. total_requests equals the number of non-empty request lines in /app/access.log.
4. unique_ips equals the number of distinct client IP addresses in the log.
5. top_path equals the single most frequently requested path in the log.
