TRUNCATE TABLE Fact_Sales, Customer_Dim, Product_Dim, Date_Dim RESTART IDENTITY CASCADE;

INSERT INTO Customer_Dim (customer_id, customer_name, city, gender) VALUES
(1, 'Amit Sharma', 'Delhi', 'Male'),
(2, 'Priya Verma', 'Mumbai', 'Female'),
(3, 'Rahul Singh', 'Bangalore', 'Male'),
(4, 'Sneha Iyer', 'Chennai', 'Female'),
(5, 'Karan Mehta', 'Delhi', 'Male');

INSERT INTO Product_Dim (product_id, product_name) VALUES
(101, 'Laptop'),
(102, 'Mobile'),
(103, 'Tablet'),
(104, 'Headphones');

INSERT INTO Date_Dim (date_id, full_date, day, month, year) VALUES
(1, '2025-01-01', 1, 1, 2025),
(2, '2025-01-02', 2, 1, 2025);

INSERT INTO Fact_Sales (sales_id, customer_id, product_id, date_id, quantity, total_amount) VALUES
(1001, 1, 101, 1, 1, 55000),
(1002, 2, 102, 2, 1, 20000),
(1003, 3, 103, 1, 2, 15000),
(1004, 1, 104, 2, 1, 3000);