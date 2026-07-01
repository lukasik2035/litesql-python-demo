# SQL Cheat Sheet

## SELECT
SELECT columns FROM table WHERE condition;
ORDER BY col ASC|DESC;
LIMIT n;

## FILTERING
= != < > <= >=  
BETWEEN a AND b  
IN (a,b,c)  
LIKE '%text%'  
IS NULL / IS NOT NULL  
AND OR NOT  

## JOINS
SELECT * FROM A JOIN B ON A.id = B.id;
LEFT JOIN (keep all left table rows)

## GROUPING
GROUP BY col;
HAVING aggregate_condition;

## AGGREGATES
COUNT(), SUM(), AVG(), MIN(), MAX()

## SUBQUERY
SELECT * FROM t WHERE col > (SELECT AVG(col) FROM t);

## CTE
WITH temp AS (
    SELECT ...
)
SELECT * FROM temp;

## WINDOW FUNCTIONS
RANK() OVER (ORDER BY col DESC)
ROW_NUMBER() OVER (ORDER BY col)

## MODIFY DATA
INSERT INTO t VALUES (...);
UPDATE t SET col = val WHERE cond;
DELETE FROM t WHERE cond;

## DDL
CREATE TABLE
DROP TABLE
ALTER TABLE

## NOTES
SQLite does not support FULL OUTER JOIN or RIGHT JOIN





# SQL Cheat Sheet (with examples)

## SELECT
SELECT first_name, last_name FROM customers;

## WHERE
SELECT * FROM customers WHERE country = 'Poland';

## ORDER BY
SELECT * FROM customers ORDER BY last_name ASC;

## LIMIT
SELECT * FROM customers LIMIT 10;

## BETWEEN
SELECT * FROM customers WHERE customer_id BETWEEN 3 AND 20;

## IN
SELECT * FROM customers WHERE country IN ('Poland', 'Germany');

## LIKE
SELECT * FROM customers WHERE first_name LIKE 'A%';

## IS NULL
SELECT * FROM customers WHERE city IS NULL;

## AND / OR
SELECT * FROM customers WHERE country = 'Poland' AND city = 'Warsaw';

## GROUP BY
SELECT country, COUNT(*) FROM customers GROUP BY country;

## HAVING
SELECT country, COUNT(*) FROM customers GROUP BY country HAVING COUNT(*) > 5;

## JOIN
SELECT c.first_name, o.order_id
FROM customers c
JOIN orders o ON c.customer_id = o.customer_id;

## LEFT JOIN
SELECT c.first_name, o.order_id
FROM customers c
LEFT JOIN orders o ON c.customer_id = o.customer_id;

## SUBQUERY
SELECT * FROM products WHERE price > (SELECT AVG(price) FROM products);

## CTE
WITH avg_price AS (
    SELECT AVG(price) AS avg_p FROM products
)
SELECT * FROM products, avg_price WHERE price > avg_price.avg_p;

## WINDOW FUNCTION
SELECT name, price,
RANK() OVER (ORDER BY price DESC) AS rnk
FROM products;

## INSERT
INSERT INTO customers (first_name, last_name) VALUES ('John', 'Smith');

## UPDATE
UPDATE customers SET city = 'London' WHERE customer_id = 1;

## DELETE
DELETE FROM customers WHERE customer_id = 10;

## CREATE TABLE
CREATE TABLE test (id INTEGER PRIMARY KEY, name TEXT);

## DROP TABLE
DROP TABLE test;

## NOTES
SQLite does not support FULL OUTER JOIN or RIGHT JOIN
SQL clause order is:
SELECT → FROM → WHERE → GROUP BY → HAVING → ORDER BY