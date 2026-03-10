# flask-BASICAuth

Simple Flask authentication with MySQL, no styling.

## DB Setup
```sql
CREATE DATABASE flask_login;
USE flask_login;
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
);
```
