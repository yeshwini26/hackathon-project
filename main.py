import pandas as pd
import sqlite3

print("STEP 1: Loading orders.csv...")
orders = pd.read_csv("orders.csv")
print("Orders Loaded Successfully!\n")

print("STEP 2: Loading users.json...")
users = pd.read_json("users.json")
print("Users Loaded Successfully!\n")

print("STEP 3: Converting restaurants.sql into database...")

# Create a database file
conn = sqlite3.connect("restaurants.db")
cursor = conn.cursor()

# Read SQL script
with open("restaurants.sql", "r", encoding="utf-8") as file:
    sql_script = file.read()

# Execute SQL commands to create table & insert data
cursor.executescript(sql_script)
conn.commit()

# Now read the restaurants table
restaurants = pd.read_sql("SELECT * FROM restaurants", conn)
print("Restaurants Loaded Successfully!\n")

print("STEP 4: Merging Orders + Users...")
orders_users = pd.merge(orders, users, on="user_id", how="left")

print("STEP 5: Merging above result + Restaurants...")
final_dataset = pd.merge(orders_users, restaurants, on="restaurant_id", how="left")

print("STEP 6: Converting order_date to proper format...")
final_dataset['order_date'] = pd.to_datetime(final_dataset['order_date'], dayfirst=True)

print("STEP 7: Saving Final Dataset...")
final_dataset.to_csv("final_food_delivery_dataset.csv", index=False)

print("\n🎉 SUCCESS 🎉")
print("final_food_delivery_dataset.csv has been created!")
print("\nPreview of Final Dataset:\n")
print(final_dataset.head())
