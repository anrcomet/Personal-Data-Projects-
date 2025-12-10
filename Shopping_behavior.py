
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load your dataset (assuming it's a CSV file)
df = pd.read_csv('shopping_behavior_updated.csv')  # Replace with your file


# Data cleaning (e.g., handle missing values)
df.dropna(subset=['Purchase Amount (USD)', 'Gender', 'Age', 'Category', 'Item Purchased'], inplace=True)

# Ensure the 'Purchase Amount (USD)' is numeric
#df['Purchase Amount (USD)'] = pd.to_numeric(df['Purchase Amount (USD)'], errors='coerce')





# Now, let's visualize the results using bar plots

# 1. Total Purchase Amount by Gender
gender_purchase = df.groupby('Gender')['Purchase Amount (USD)'].sum().reset_index()

# 2. Total Purchase Amount by Age (let's categorize the age groups for better understanding)
bins = [18, 25, 35, 45, 60, 100]
labels = ['18-25', '26-35', '36-45', '46-60', '60+']
df['Age Group'] = pd.cut(df['Age'], bins=bins, labels=labels, right=False)
age_purchase = df.groupby('Age Group')['Purchase Amount (USD)'].sum().reset_index()

# 1. Gender Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=gender_purchase, x='Gender', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Gender')
plt.xlabel('Gender')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 2. Age Group Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=age_purchase, x='Age Group', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Age Group')
plt.xlabel('Age Group')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 3. Total Purchase Amount by Size
size_purchase = df.groupby('Size')['Purchase Amount (USD)'].sum().reset_index()

# 3. Size Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=size_purchase, x='Size', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Size')
plt.xlabel('Size')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 4. Total Purchase Amount by Category
category_purchase = df.groupby('Category')['Purchase Amount (USD)'].sum().reset_index()

# 4. Category Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=category_purchase, x='Category', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Category')
plt.xlabel('Category')
plt.ylabel('Total Purchase Amount (USD)')
plt.xticks(rotation=45)
plt.show()


# 5. Total Purchase Amount by Season
season_purchase = df.groupby('Season')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=season_purchase, x='Season', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('Season')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 6. Total Purchase Amount by Shipping Type
shipping_purchase = df.groupby('Shipping Type')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=shipping_purchase, x='Shipping Type', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('Shipping')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 7. Total Purchase Amount by Subscription Status
subscription_purchase = df.groupby('Subscription Status')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=subscription_purchase, x='Subscription Status', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('Subsciption')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()


# 8. Total Purchase Amount by Discount Applied
discount_purchase = df.groupby('Discount Applied')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=discount_purchase, x='Discount Applied', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('Discount')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 9. Total Purchase Amount by Promo Code Used
promo_purchase = df.groupby('Promo Code Used')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=promo_purchase, x='Promo Code Used', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('promo')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 10. Total Purchase Amount by Payment Method
payment_method_purchase = df.groupby('Payment Method')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=payment_method_purchase, x='Payment Method', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('payment method')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()

# 11. Total Purchase Amount by Frequency of Purchases (this can be done by creating a 'Frequency' column, if it doesn't already exist)
frequency_purchase = df.groupby('Frequency of Purchases')['Purchase Amount (USD)'].sum().reset_index()

# 5. Season Purchase Analysis
plt.figure(figsize=(8,6))
sns.barplot(data=frequency_purchase, x='Frequency of Purchases', y='Purchase Amount (USD)')
plt.title('Total Purchase Amount by Season')
plt.xlabel('frequency')
plt.ylabel('Total Purchase Amount (USD)')
plt.show()