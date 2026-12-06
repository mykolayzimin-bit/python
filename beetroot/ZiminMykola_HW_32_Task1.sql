-- Task1

--1. write a query in SQL to display the first name, last name, department number, and department name for each employee
SELECT 
    e.first_name, 
    e.last_name, 
    e.department_id, 
    d.department_name 
FROM employees AS e
LEFT JOIN department AS d 
    ON e.department_id = d.department_id;
    --INNER JOIN is not proper here, for it extracts only those of employees who have department. But the condition is: "for each employee".

--2. write a query in SQL to display the first and last name, department, city, and state province for each employee
SELECT 
    e.first_name, 
    e.last_name,  
    d.department_name,
	l.city,
	l.state_province
FROM employees AS e
LEFT JOIN department AS d 
    ON e.department_id = d.department_id
LEFT JOIN locations AS l 
    ON d.location_id = l.location_id;

--3. write a query in SQL to display the first name, last name, department number, and department name, for all employees for departments 80 or 40
SELECT 
    e.first_name, 
    e.last_name, 
    e.department_id, 
    d.department_name
FROM employees AS e
INNER JOIN department AS d 
    ON e.department_id = d.department_id
WHERE e.department_id = 80 OR e.department_id = 40;

--4. write a query in SQL to display all departments including those where does not have any employee
SELECT
    d.department_id,
    d.department_name, 
    e.first_name, 
    e.last_name
FROM department AS d
LEFT JOIN employees AS e
    ON e.department_id = d.department_id;

--5. write a query in SQL to display the first name of all employees including the first name of their manager
SELECT e.first_name, m.first_name AS manager_name
FROM employees e
LEFT JOIN employees m
ON e.manager_id = m.employee_id

--6. write a query in SQL to display the job title, full name (first and last name ) of the employee, and the difference between the maximum salary for the job and the salary of the employee
SELECT j.job_title AS job_title, e.first_name || ' ' || e.last_name AS full_name,
j.max_salary - e.salary AS salary_difference
FROM employees e LEFT JOIN jobs j ON e.job_id = j.job_id;

--7. write a query in SQL to display the job title and the average salary of employees
SELECT j.job_title AS job_title,
AVG(e.salary) AS average_salary
FROM employees e INNER JOIN jobs j ON e.job_id = j.job_id
GROUP BY j.job_title

--8. write a query in SQL to display the full name (first and last name), and salary of those employees who work in any department located in London
SELECT e.first_name || ' ' || e.last_name AS full_name, e.salary AS salary
FROM employees AS e
INNER JOIN department AS d 
    ON e.department_id = d.department_id
INNER JOIN locations AS l 
    ON d.location_id = l.location_id
WHERE l.city = 'London';

--9. write a query in SQL to display the department name and the number of employees in each department
SELECT d.department_name, COUNT(e.employee_id) AS employee_count FROM department d
LEFT JOIN employees e
ON d.department_id = e.department_id
GROUP BY d.department_name;