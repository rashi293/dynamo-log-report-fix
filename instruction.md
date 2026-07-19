An Apache-style access log is at /app/access.log. Parse every non-empty line and write
/app/report.json as a JSON object with exactly these keys:

1. "total_requests" — integer count of non-empty log lines.
2. "unique_ips" — integer count of distinct client IP addresses (the first field on each line).
3. "top_path" — string path that appears most often in the HTTP request (the path from the quoted request, e.g. GET /index.html).

Do not modify /app/access.log.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
