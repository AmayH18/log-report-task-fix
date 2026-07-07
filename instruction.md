There is an Apache-style access log at `/app/access.log` in the working directory.



Parse the log and write a JSON object to `/app/report.json` containing exactly

these three keys:



\- `total\_requests` — the total number of log lines (requests) in the file

\- `unique\_ips` — the count of distinct client IP addresses across all requests

\- `top\_path` — the single request path (e.g. `/index.html`) that occurs most

&#x20; often across all requests



Save this JSON object to `/app/report.json`. That exact path and filename are

required — this is where your work will be checked.

