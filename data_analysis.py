import pandas as pd
import matplotlib.pyplot as plt


# Load CSV file
data = pd.read_csv("sales_data.csv")

print("Original Data:")
print(data)


# Check missing values
print("\nMissing Values:")
print(data.isnull().sum())


# Remove duplicates
data = data.drop_duplicates()


# Filter Electronics products
electronics = data[data["Category"] == "Electronics"]

print("\nElectronics Products:")
print(electronics)


# Group by Category and calculate total quantity sold
category_sales = data.groupby("Category")["Quantity"].sum()

print("\nTotal Quantity Sold by Category:")
print(category_sales)


# Create a new column for Total Sales
data["Total_Sales"] = data["Price"] * data["Quantity"]

# Find city with highest sales
city_sales = data.groupby("City")["Total_Sales"].sum()

print("\nTotal Sales by City:")
print(city_sales)


# Plot graph
city_sales.plot(
    kind="bar",
    title="Sales by City"
)

plt.xlabel("City")
plt.ylabel("Sales Amount")
plt.show()