import pandas as pd
import sqlite3

df=pd.read_csv("sales_data.csv")

print("SALES INFORMATION\n")
print(f"{df.info()}\n")

print("SALES STATISTICS\n")
print(f"{df.describe()}\n")

print("BIG PROCESSES\n")
df.set_index("order_id",inplace=True)
big=df["total_sale"].sort_values(ascending=False)
print(big.head(5),"\n")

print("SALES BY PRODUCTS\n")
pro=df.groupby("product")["total_sale"].sum().sort_values(ascending=False)
print(pro,"\n")

print("SALES BY REGION\n")
reg=df.groupby("region")["total_sale"].sum().sort_values(ascending=False)
print(reg,"\n")

print("SALES BY REPRESENTANTS \n")
rep=df.groupby("sales_rep")["total_sale"].sum().sort_values(ascending=False)
print(rep,"\n")

print(f"""
    BEST PRODUCT: { pro.head(1)}\n 
    BEST REGION: {reg.head(1)}\n
    BEST REPRESENTANT: {rep.head(1)}
    """)


con=sqlite3.connect("sales.db")

cur=con.cursor()

df.to_sql('sales', con, index=False, if_exists='replace')

# delete unimportant processes
cur.execute("DELETE FROM sales WHERE total_sale < 1000")

# error laptop price 
cur.execute("""UPDATE sales
            SET unit_price =unit_price*1.2
            ,total_sale = quantity * unit_price * 1.2
            WHERE product='Laptop'
            """)

# add new processes
new_orders = [
    ('2025-07-01', 'Laptop', 'Electronics', 
    'Cairo', 'Ahmed', 2, 18000, 36000),
    ('2025-07-02', 'Tablet', 'Electronics',
    'Giza', 'Mona', 5, 7000, 35000),
    ('2025-07-03', 'Mouse', 'Accessories',
    'Aswan', 'Sara', 3, 150, 450)
]

cur.executemany("""INSERT INTO sales VALUES 
                (?,?,?,?,?,?,?,?)""",
                new_orders)

con.commit()

cur.execute("""
SELECT product, SUM(total_sale) as total
FROM sales
GROUP BY product
ORDER BY total DESC
""")

print("SALES BY PRODUCTS AFTER UPDATE\n")
new=cur.fetchall()
for n in new :
    print(n)

