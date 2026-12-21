# 🎧 Sonora Audio

## E-Commerce Order Processing System

**Alexandria National University**  
**Faculty of Engineering**  
**Introduction to Database Systems**  
**Fall 2026**

---

## 👨‍🏫 Academic Supervision

**Course Instructor**

- Dr. Yasser Fouad

**Teaching Assistants**

- Eng. Abdallah Elsayed
- Eng. Basem Hesham
- Eng. Danny Hossam

---

## 👥 Team Members

| Student Name | Student ID |
|--------------|------------|
| Mohamed Roshday | 2304155 |
| Omar Abdelkareem | 2304060 |
| Ahmed Khaled | 2304074 |

### Team Contributions

All team members worked collaboratively throughout the project, sharing responsibilities across the different stages of development.

The team's shared contributions included:

- Business requirements analysis.
- Database design and normalization.
- Entity Relationship Diagram (ERD) review.
- Database implementation and integration.
- Frontend and backend development.
- System testing and debugging.
- Documentation and project preparation.

The team followed a collaborative approach, with members participating across multiple components and reviewing the overall system together.

### AI Assistance

AI tools were used to generate website code, SQL scripts and the ERD, as documented in the project report.

---

## 📖 Project Overview

Sonora Audio is a database-driven e-commerce application designed to manage the complete order processing lifecycle of an online audio equipment store.

The system provides an interactive shopping experience for customers and a centralized management dashboard for administrators.

It integrates a relational database with a web-based interface to manage products, customers, inventory, purchases, promotional codes and sales reports.

The project demonstrates practical database concepts, including normalization, relational modeling, data integrity, transaction management and automated database triggers.

---

## 🎯 Project Objectives

- Design and implement a normalized relational database.
- Maintain data consistency and integrity.
- Implement reliable transaction processing.
- Manage customer orders and shopping carts.
- Automate inventory updates.
- Support supplier order management.
- Generate meaningful business reports.
- Integrate the database with a functional web application.

---

## 🚀 System Features

### Customer Features

| ID | Feature | Description |
|----|---------|-------------|
| C1 | Account Management | Registration, login, logout and profile updates |
| C2 | Product Search | Search, filter, sort and check availability |
| C3 | Shopping Cart | Add, remove and update product quantities |
| C4 | Checkout | Apply promotional codes and simulate payments |
| C5 | Order History | View previous orders and payment receipts |

### Administrator Features

| ID | Feature | Description |
|----|---------|-------------|
| A1 | Product Management | Add and update products |
| A2 | Inventory Management | Monitor stock levels and reorder products |
| A3 | Supplier Orders | Confirm deliveries and update inventory |
| A4 | Promotion Management | Create, activate and deactivate discount codes |
| A5 | Reports | Monitor sales and business performance |

### Administrative Reports

- Sales Reports
- Top Customers
- Best-Selling Products
- Pending Supplier Orders
- Promotional Code Usage

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| HTML5 | Website structure |
| CSS3 | Styling and responsive design |
| JavaScript | Client-side functionality |
| Python | Backend development |
| SQLite | Relational database management |
| SQL | Database creation and manipulation |
| Mermaid | Entity Relationship Diagram |
| GitHub | Source code hosting and submission |

---

## 🗄️ Database Design

The database consists of eight relational tables.

| Table | Description |
|-------|-------------|
| users | Customer and administrator accounts |
| products | Product information, prices and stock levels |
| suppliers | Supplier information |
| cart | Customer shopping cart items |
| orders | Customer orders and payment information |
| lines | Individual products within each order |
| purchases | Supplier orders and delivery information |
| promos | Promotional codes and discount percentages |

### Database Relationships

The database uses primary keys, foreign keys and composite keys to establish relationships and maintain referential integrity.

![Entity Relationship Diagram](ERD.svg)

[View Full ERD](ERD.pdf)

---

## 📐 Database Normalization

The database is designed to satisfy Third Normal Form (3NF).

### First Normal Form (1NF)

- Each attribute contains an atomic value.
- Repeating groups are eliminated.
- Each record is uniquely identifiable.

### Second Normal Form (2NF)

- Non-key attributes depend on the entire primary key.
- Partial dependencies are eliminated.
- Order details and shopping cart items use composite keys.

### Third Normal Form (3NF)

- Transitive dependencies are eliminated.
- Customer, supplier and promotional information are stored separately.
- Calculated order totals are provided through a database view.

---

## 🔐 Data Integrity and Constraints

The database implements multiple integrity mechanisms.

- Primary Key Constraints
- Foreign Key Constraints
- Unique Constraints
- NOT NULL Constraints
- CHECK Constraints
- Composite Primary Keys
- Database Triggers
- STRICT Tables
- Partial Unique Indexes

Passwords are stored using salted PBKDF2-HMAC-SHA256 hashes.

### Database Triggers

Database triggers are used to:

- Prevent invalid shopping cart quantities.
- Prevent insufficient stock transactions.
- Automatically deduct stock after order placement.
- Automatically increase stock after supplier delivery.
- Prevent duplicate delivery confirmations.
- Protect historical order records.
- Preserve promotional discount rates.

---

## 🔄 Transaction Management

The checkout process is executed within a database transaction to maintain atomicity and consistency.

The system performs the following operations:

1. Validate customer authentication.
2. Retrieve shopping cart items.
3. Validate promotional codes.
4. Calculate the final payment amount.
5. Create the customer order.
6. Insert order items and deduct inventory.
7. Process the simulated payment.
8. Clear the shopping cart.
9. Commit the transaction.

If any operation fails, the transaction is rolled back and the previous database state is restored.

---

## 📁 Project Structure

```text
project-<group-id>/
│
├── README.md
├── report.pdf
├── Report.html
├── database_DDL.sql
├── database_DML.sql
├── ERD.pdf
├── ERD.svg
├── ERD.mmd
├── Windows.bat
├── Check.bat
├── Start-Here.txt
├── photos.txt
├── .gitignore
│
├── website/
│   ├── index.html
│   ├── server.py
│   ├── check.py
│   ├── font.woff2
│   ├── OFL.txt
│   └── img/
│
├── runtime/
│   └── Embedded Python Runtime
│
└── screens/
    └── Application Screenshots
```

---

## ⚙️ Installation and Execution

### Method 1 — Windows Quick Start

The project includes an embedded Python runtime for Windows 10/11 (64-bit).

No additional installation is required when using the complete project package.

1. Download or clone the repository.
2. Extract all files into a writable directory.
3. Open the main project folder.
4. Double-click `Windows.bat`.
5. The local server will start automatically.
6. The application will open in your default browser.

Keep the terminal window open while using the application.

### Method 2 — Manual Execution

#### Requirements

- Python 3.11 or later
- SQLite 3.37 or later
- A modern web browser

Open a terminal inside the project directory and execute:

```bash
python website/server.py
```

On Linux or macOS:

```bash
python3 website/server.py
```

Open the local URL displayed in the terminal.

No third-party Python packages are required.

---

## 💾 Database Initialization

The database is automatically initialized during the first application startup.

The system executes:

1. `database_DDL.sql` — Creates tables, constraints, indexes, triggers and views.
2. `database_DML.sql` — Inserts sample records for demonstration.

A local SQLite database file named `shop.db` is automatically generated.

The database preserves changes across application restarts, including:

- Registered accounts
- Updated customer information
- Shopping cart items
- Customer orders
- Inventory changes
- Supplier orders
- Promotional codes

Authentication sessions are maintained in server memory and expire after eight hours or a server restart.

---

## 🔑 Demo Accounts

The following accounts are available for demonstration purposes.

| Role | Email | Password |
|------|-------|----------|
| Administrator | admin@sonora.test | Sonora!26 |
| Customer | nour@sonora.test | Sonora!26 |
| Customer | omar@sonora.test | Sonora!26 |

These credentials are intended exclusively for local demonstration.

### Promotional Codes

| Code | Discount | Status |
|------|----------|--------|
| WAVE15 | 15% | Active |
| HELLO10 | 10% | Active |
| OLD20 | 20% | Inactive |

---

## 🧪 Testing and Validation

The project includes an automated backend testing script.

### Windows

Double-click:

```text
Check.bat
```

### Manual Testing

```bash
python website/check.py
```

### Automated Test Coverage

- User authentication and role permissions
- Duplicate email prevention
- Input validation
- Database constraints
- Referential integrity
- Promotional code validation
- Payment failure rollback
- Stock availability validation
- Competing shopping carts
- Supplier delivery confirmation
- Successful checkout
- Historical price preservation
- Revenue calculation
- Database integrity verification

The automated tests use an isolated in-memory database and do not modify the main application database.

### Expected Results

```text
PASS: login, roles, unique emails, quantity and promo validation
PASS: direct SQL constraints, references and protected history
PASS: 15% discount and full rollback after payment failure
PASS: competing carts, no partial deductions, customer isolation
PASS: single receipt, successful checkout, historical prices, revenue and integrity
```

---

## 🛒 Suggested Demonstration

### Customer Demonstration

1. Register a new customer account.
2. Update the customer profile.
3. Search for Pulse Pro.
4. Add the product to the shopping cart.
5. Apply the promotional code WAVE15.
6. Select Decline test to demonstrate transaction rollback.
7. Complete checkout using Demo wallet.
8. Open order history and review the receipt.

### Administrator Demonstration

1. Sign in using the administrator account.
2. Add a new product.
3. Update the product price.
4. Identify low-stock products.
5. Create a supplier order.
6. Confirm the supplier delivery.
7. Create or deactivate a promotional code.
8. Review all five administrative reports.

---

## 📊 Example Checkout Calculation

| Description | Amount |
|-------------|--------|
| Product | Pulse Pro |
| Original Price | 3,499.00 EGP |
| Promotional Code | WAVE15 |
| Discount | 15% |
| Discount Amount | 524.85 EGP |
| Final Price | 2,974.15 EGP |

All monetary values are stored internally as integer piastres to avoid floating-point precision issues.

---

## 🔧 Troubleshooting

### The application does not open automatically

Copy the local URL displayed in the terminal and open it manually in your browser.

### The database needs to be reset

1. Stop the application server.
2. Move the existing `shop.db` file to a backup directory.
3. Restart the application.
4. A fresh database will be generated automatically.

### Python is not installed

Use the included `Windows.bat` file with the complete runtime folder on a supported Windows system.

---

## 📚 Project Documentation

- [Project Report](report.pdf)
- [Entity Relationship Diagram](ERD.pdf)
- [Database DDL Script](database_DDL.sql)
- [Database DML Script](database_DML.sql)
- [Website Source Code](website/)
- [Automated Tests](website/check.py)
- [Image Credits](photos.txt)

---

## 📝 Project Scope

This application is intended for academic and local demonstration purposes.

- Payments are simulated.
- No real financial transactions are processed.
- Sample customer and supplier information is fictional.
- The application runs locally using SQLite.
- The system is not intended for public production deployment.

---

## 🎓 Academic Information

**University:** Alexandria National University  
**Faculty:** Faculty of Engineering  
**Course:** Introduction to Database Systems  
**Semester:** Fall 2026  
**Project:** E-Commerce Order Processing System  

---

<div align="center">

### Sonora Audio

**E-Commerce Order Processing System**

Alexandria National University | Fall 2026

</div>
