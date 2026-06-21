# Sales Data Analysis with Pandas & SQLite

A beginner-friendly data analysis project built while starting my Machine Learning journey. The goal was to practice the core tools every ML pipeline relies on for data handling: **Pandas** and **SQL (SQLite)**.

## 📊 Dataset

A mock sales dataset (`sales_data.csv`) containing 50 transactions with the following columns:

| Column | Description |
|---|---|
| order_id | Unique order identifier |
| order_date | Date of the transaction |
| product | Product name |
| category | Product category (Electronics / Accessories) |
| region | Sales region |
| sales_rep | Sales representative |
| quantity | Units sold |
| unit_price | Price per unit |
| total_sale | Total value of the transaction |

## 🛠️ Tools & Skills Practiced

### Pandas
- Data exploration (`info()`, `describe()`)
- Identifying outliers using mean vs. median
- Sorting and filtering (`sort_values`, `head`)
- Aggregation with `groupby` (by product, region, sales rep)

### SQLite / SQL
- Loading a DataFrame into a SQL table (`to_sql`)
- Writing analytical queries (`SELECT`, `GROUP BY`, `ORDER BY`)
- Data manipulation: `DELETE`, `UPDATE`, `INSERT` (including `executemany`)
- Re-running analysis after data changes to compare results

## 🔍 Key Insights

- **Best-selling product:** Tablet
- **Top region:** Giza
- **Top sales rep:** Youssef
- The mean total sale (~21,216) was much higher than the median (~8,200), revealing a right-skewed distribution driven by a handful of large transactions.

## 📂 Project Structure

```
├── sales_data.csv      # Raw dataset
├── analysis.py         # Main analysis script (Pandas + NumPy + SQLite)
├── sales.db            # SQLite database generated from the CSV
└── README.md
```

---
*This project is part of my self-learning path toward Machine Learning, focused on mastering data fundamentals before moving to modeling.*
