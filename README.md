# 📦 StockFlow - Inventory Management System

## 🚀 Overview

StockFlow is a simple B2B SaaS inventory management system. It helps companies manage products across multiple warehouses, track inventory levels, and get low stock alerts.

This project was built as part of a backend case study.

---

## ✅ Features

* Create products with unique SKU
* Track inventory per warehouse
* Supplier information included
* Low stock alert API
* Basic validation and error handling

---

## 🛠️ Tech Stack

* Python (Flask)
* SQLite (for simplicity)
* SQLAlchemy ORM

---

## ⚙️ Setup Instructions

```bash
pip install -r requirements.txt
python app.py
```

---

## 🔗 API Endpoints

### Create Product

POST /api/products

### Low Stock Alerts

GET /api/companies/{company_id}/alerts/low-stock

---

## 📊 Assumptions

* SKU is globally unique
* Low stock threshold is stored per product
* Recent sales = last 30 days (assumed)
* One supplier per product (simplified)

---

## ❓ Open Questions

* Can products have multiple suppliers?
* What defines "recent sales activity"?
* Should threshold vary by warehouse?

---

## 👩‍💻 Author

Sakshi Sapkal
