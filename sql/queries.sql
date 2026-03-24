-- edtech-support-intelligence/sql/queries.sql
-- Core investigation queries for a support operations review.

-- 1) Ticket volume by issue type
SELECT
    issue_type,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY issue_type
ORDER BY ticket_count DESC;

-- 2) Average first response time by severity
SELECT
    severity,
    AVG(first_response_hours) AS avg_first_response_hours
FROM tickets
GROUP BY severity
ORDER BY avg_first_response_hours DESC;

-- 3) SLA breaches by product area
SELECT
    product_area,
    COUNT(*) AS sla_breaches
FROM tickets
WHERE sla_breached = 1
GROUP BY product_area
ORDER BY sla_breaches DESC;

-- 4) Open or pending tickets older than 24 hours
SELECT
    ticket_id,
    issue_type,
    severity,
    status,
    first_response_hours
FROM tickets
WHERE status IN ('open', 'pending_customer')
  AND first_response_hours > 24
ORDER BY first_response_hours DESC;

-- 5) Root cause analysis by issue type
SELECT
    issue_type,
    root_cause_category,
    COUNT(*) AS occurrences
FROM tickets
GROUP BY issue_type, root_cause_category
ORDER BY issue_type, occurrences DESC;

-- 6) Monthly trend of created tickets
SELECT
    DATE_TRUNC('month', created_at) AS month,
    COUNT(*) AS ticket_count
FROM tickets
GROUP BY month
ORDER BY month;
