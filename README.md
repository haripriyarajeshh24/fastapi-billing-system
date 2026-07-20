# Billing System

A billing system developed using FastAPI, SQLAlchemy, PostgreSQL and Jinja2 Templates.

## Features

- Product Management
- Billing Generation
- Dynamic Product Selection
- Tax Calculation
- Balance Denomination Calculation
- Purchase History
- Background Email Sending

## Prerequisites

- Python 3.13
- PostgreSQL
- pip

## Installation

1. Clone the project

```bash
git clone <https://github.com/haripriyarajeshh24/fastapi-billing-system>
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Linux/macOS

```bash
source venv/bin/activate
```

Windows

```bash
venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Create a PostgreSQL database

Example:

```
billing_system
```

6. Configure the `.env` file

Example:

```env
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=billing_system

MAIL_USERNAME=your_email@gmail.com
MAIL_PASSWORD=your_app_password
MAIL_FROM=your_email@gmail.com
```

7. Seed the product table

```bash
python seed.py
```

8. Run the application

```bash
uvicorn app.main:app --reload
```

Open:

```
http://127.0.0.1:8000
```

## Assumptions

- Product ID is unique.
- Stock is reduced after a successful purchase.
- Customer should pay at least the bill amount.
- Invoice email is sent using Gmail SMTP.
- Change is calculated using available shop denominations.
