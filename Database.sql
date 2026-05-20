CREATE DATABASE loan_db;

USE loan_db;

CREATE TABLE predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    applicant_income FLOAT,
    loan_amount FLOAT,
    credit_history FLOAT,
    prediction VARCHAR(50)
);

SHOW TABLES;
select*from predictions;