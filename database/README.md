# Cafelytics Database Documentation

## 1. Database Information

- Database Name: `cafelytics_db`
- Database: MySQL
- Database Developer: Arjun

## 2. Database Tables

| Table | Purpose |
|---|---|
| branches | Stores cafe branch information |
| users | Stores user accounts and roles |
| categories | Stores product categories |
| products | Stores menu products |
| sales | Stores sales transactions |
| sale_items | Stores individual sale records |
| inventory_items | Stores ingredient and stock information |
| recipes | Stores product recipe mappings |
| recipe_ingredients | Maps recipes to inventory ingredients |
| stock_movements | Tracks inventory changes |

## 3. SQL Files

- `schema.sql` – Creates database tables and relationships.
- `analytics_queries.sql` – Contains dashboard analytics queries.
- `optimization.sql` – Contains indexes and dashboard views.
- `procedures.sql` – Contains stored procedures.
- `relationships.md` – Documents database relationships.
- `diagrams/cafelytics_erd.png` – Database ER diagram.

## 4. Local Database Setup

1. Install MySQL Server.
2. Start MySQL service.
3. Create database using `schema.sql`.
4. Execute other SQL files in MySQL Workbench.
5. Verify tables using `SHOW TABLES;`.

## 5. Backend Connection Details

Backend developer Ayush should configure:

- Host: `localhost`
- Port: `3306`
- Database: `cafelytics_db`
- Username: Local MySQL username
- Password: Local MySQL password

Credentials must be stored in environment variables and never committed to GitHub.

## 6. Backend Integration Requirements

The FastAPI backend will use this database for:

- Product management
- Sales management
- Dashboard analytics
- Inventory management
- Recipe and ingredient mapping
- Stock movement tracking