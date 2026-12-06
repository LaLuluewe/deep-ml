-- Employees per department
SELECT department_id, COUNT(*) as headcount
FROM employees
GROUP by department_id