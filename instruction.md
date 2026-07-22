There's an access log at /app/access.log. Parse it and write a summary report to
/app/report.json as a JSON object with exactly these keys: total_requests (integer,
the number of non-blank log lines), unique_ips (integer, the count of distinct
client IPs in the first field of each line), and top_path (string, the request
path with the most occurrences across all lines, taken from the quoted request
line, e.g. "/index.html").

Success criteria:
1. /app/report.json exists and contains valid JSON.
2. total_requests equals the number of non-blank lines in /app/access.log.
3. unique_ips equals the number of distinct client IP addresses in the log.
4. top_path equals the single most frequently requested path in the log.
