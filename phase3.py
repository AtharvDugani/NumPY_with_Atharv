import numpy as np
import matplotlib.pyplot as plt

#           ["Milk", "Bread", "Eggs", "Rice", "Oil"]
prices = np.array([120, 99, 75, 150, 200])
# Corresponding to:


sales = np.array([
    [10, 20, 15, 5,  2],   # Day 1
    [12, 22, 14, 6,  3],   # Day 2
    [9,  17, 13, 5,  1],   # Day 3
    [15, 25, 18, 7,  4],   # Day 4
    [14, 21, 17, 6,  3],   # Day 5
    [11, 19, 16, 5,  2],   # Day 6
    [13, 23, 20, 8,  5]    # Day 7
])

# print("Shape of sales data:",np.shape(sales))
# print("Dimension of sales data: ",sales.ndim)
# print("Size of sales data: ",sales.size)
# print("Dimension of sales data: ",sales.ndim)

# --------------------------------------------------------------------------------------------------------------------

# print("Total Units sold per product: ", sales.sum(axis=0))

# print("Total Unit sold per day: ",sales.sum(axis=1))

# print("Total sales per product in week: ",sales.sum(axis=0)*prices)

# print("Average sale of product in a week: ",sales.mean(axis=0))

# print("Days where egg is sold more than 15 units:\n",sales[sales[:,2]>15])

# print("Unit sold of milk per day:\n",sales[:, :1])

# print("Total sales revenue of milk in week:\n",sum(sales[:, :1]*prices[0]))

# print("Maximum Unit slod in a day:",sales.max(axis=1))

# cumsum = np.cumsum(sales,axis=1)
# print(cumsum)


# sorted = np.sort(sales,axis=0)
# print("Data sorted by unit sold per day:\n",sorted)

# --------------------------------------------------------------------------------------------------------------------

# 1. Total Units Sold per Product (Bar Chart)

# total_units = sales.sum(axis=0)
# plt.bar(["Milk", "Bread", "Eggs", "Rice", "Oil"], total_units)
# plt.xlabel("Products")
# plt.ylabel("Total Units Sold")
# plt.title("Weekly Sales per Product")
# plt.show()

# --------------------------------------------------------------------------------------------------------------------

# 2. Daily Revenue Chart (Line Chart)
# daily_revenue = (sales * prices).sum(axis=1)
# plt.plot(range(1,8),daily_revenue)
# plt.xlabel("Days")
# plt.ylabel("Revenue")
# plt.title("Daily Revenue Trend")
# plt.show()


# --------------------------------------------------------------------------------------------------------------------


# 3. Product Sales Distribution (Pie Chart)
# total_units = sales.sum(axis=0)
# plt.pie(total_units, labels=["Milk","Bread","Eggs","Rice","Oil"], autopct="%1.1f%%")
# plt.title("Product Sales Distribution")
# plt.show()


# --------------------------------------------------------------------------------------------------------------------


# revenue = prices*sales
# print(revenue)
# cumsum = np.cumsum(revenue, axis=1)
# plt.figure(figsize=(10,6))
# plt.plot(np.mean(cumsum , axis=0))
# plt.title("Average cumultive sales per day")
# plt.xlabel("Days")
# plt.ylabel("Sales")
# plt.grid(True)
# plt.show()


# --------------------------------------------------------------------------------------------------------------------

# 4. Units Sold Each Day (Stacked Bar Chart)
# days = ["Day 1","Day 2","Day 3","Day 4","Day 5","Day 6","Day 7"]
# for i in range(len(prices)):
#     plt.bar(days, sales[:, i], bottom=sales[:,:i].sum(axis=1), label=["Milk","Bread","Eggs","Rice","Oil"][i])

# plt.legend()
# plt.title("Daily Product-wise Sales")
# plt.show()
