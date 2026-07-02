Analyze the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`.

The report must be a JSON object with exactly these fields:

1. `total_requests`: the number of non-empty log lines in `/app/access.log`.
2. `unique_ips`: the number of distinct client IP addresses. The client IP is the
   first whitespace-separated token on each non-empty log line.
3. `top_path`: the request path that appears most often in the quoted HTTP request
   portion of the log line. For example, in `"GET /index.html HTTP/1.1"`, the path
   is `/index.html`.

For this task, every non-empty line contains one HTTP request. If multiple paths
are tied for most requests, choose the path that appears first among the tied paths
in `/app/access.log`.
