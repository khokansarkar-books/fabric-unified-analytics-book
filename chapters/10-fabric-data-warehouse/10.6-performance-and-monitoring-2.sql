-- The slowest queries of the last week
SELECT TOP 10 start_time, total_elapsed_time_ms, command
FROM queryinsights.exec_requests_history
WHERE start_time >= DATEADD(day, -7, GETDATE())
ORDER BY total_elapsed_time_ms DESC;
