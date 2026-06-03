# inventory-system
Desktop inventory viewer built with Python &amp; PyQt5 — shows stock levels and sales statistics from a local JSON file.
# 📦 Inventory Management System

A desktop inventory viewer built with **Python** and **PyQt5**.  
Developed as part of my programming learning journey at **Najot Ta'lim**.

---

## 🖥️ What It Does

The app reads from a local `sales.json` file and displays two views via clickable buttons:

- **Products** — shows each product and its current stock quantity
- **Statistics** — shows total units sold, the best-selling product, and total number of products in the system

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Core language |
| PyQt5 | Desktop GUI framework |
| JSON | Local data storage |

---

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install PyQt5
```

### 2. Make sure `sales.json` is in the same folder as `project.py`

The app reads product and sales data from this file. Example structure:

```json
{
    "products": [
        {"name": "Samsung Galaxy A55", "price": 450, "total": 6}
    ],
    "sales": [
        {"product": "Samsung Galaxy A55", "qty": 3}
    ]
}
```

### 3. Run the app

```bash
python project.py
```

---

## 📁 Project Structure
---
inventory-system/
│
├── project.py       # Main app — UI layout and business logic
├── sales.json       # Local data file (products + sales)
└── README.md

## 🎯 What I Practiced

- Building desktop GUIs with PyQt5 (`QWidget`, `QGridLayout`, `QPushButton`, `QTextEdit`)
- Reading and parsing JSON files in Python
- Separating data loading logic from UI logic
- Iterating over data to compute simple statistics (totals, max values)

---

## 👤 Author

**George** — Backend development student based in Uzbekistan  
📧 workgeorgeparker17@gmail.com  
🐙 [github.com/workgeorgeparker17-stack](https://github.com/workgeorgeparker17-stack)
