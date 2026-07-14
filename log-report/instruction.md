Analyze the Apache-style access log at `/app/access.log` and write a summary to
`/app/report.json`.

Success criteria:

1. `/app/report.json` exists and contains a valid JSON object.
2. The object contains exactly these three keys: `total_requests`, `unique_ips`,
   and `top_path`.
3. `total_requests` is an integer equal to the number of non-empty log entries.
4. `unique_ips` is an integer equal to the number of distinct client IP
   addresses (the first field of each log entry).
5. `top_path` is a string containing the most frequently requested URL path from
   the quoted HTTP request field, regardless of request method.

Derive all values from the log rather than hard-coding the report.
