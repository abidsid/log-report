There is an Apache-style access log at /app/access.log. Analyze the traffic and write
a JSON summary to /app/report.json with exactly these fields:

- `total_requests`: total number of log lines (integer)
- `unique_ips`: number of distinct client IPs (integer)
- `top_path`: the single most-requested request path (string)
