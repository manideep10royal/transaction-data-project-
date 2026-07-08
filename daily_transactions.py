import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
from datetime import datetime

# ==================== 1. DATA LOADING ====================
print("="*60)
print("DAILY HOUSEHOLD TRANSACTIONS ANALYSIS")
print("="*60)

data_dir = os.path.dirname(__file__)
data = pd.read_csv(os.path.join(data_dir, 'Daily Household Transactions.csv'))

# ==================== 2. EXPLORATORY DATA ANALYSIS ====================
print("\n📊 DATASET OVERVIEW")
print("-" * 60)
print(f"Dataset Shape: {data.shape[0]} rows, {data.shape[1]} columns")
print("\nFirst 5 rows:")
print(data.head())

print("\nData Types:")
print(data.dtypes)

print("\nMissing Values:")
missing = data.isnull().sum()
print(missing[missing > 0])

print("\nBasic Statistics (Amount column):")
print(data['Amount'].describe())

# ==================== 3. DATA CLEANING ====================
print("\n🔧 DATA CLEANING")
print("-" * 60)
# Convert date column
data['Date'] = pd.to_datetime(data['Date'], format='%d/%m/%Y %H:%M:%S', errors='coerce')

# Extract time features
data['month'] = data['Date'].dt.month
data['day'] = data['Date'].dt.day
data['year'] = data['Date'].dt.year
data['day_of_week'] = data['Date'].dt.day_name()
data['hour'] = data['Date'].dt.hour
data['date_only'] = data['Date'].dt.date

# Fill missing subcategory with 'Other'
data['Subcategory'] = data['Subcategory'].fillna('Other')
data['Note'] = data['Note'].fillna('No Note')

print("✓ DateTime features extracted")
print(f"✓ Missing values handled")
print(f"✓ Data ready for analysis")

# ==================== 4. INCOME vs EXPENSE ANALYSIS ====================
print("\n💰 INCOME VS EXPENSE ANALYSIS")
print("-" * 60)

# Separate income and expense
income_data = data[data['Income/Expense'] == 'Income']
expense_data = data[data['Income/Expense'] == 'Expense']

total_income = income_data['Amount'].sum()
total_expense = expense_data['Amount'].sum()
net_balance = total_income - total_expense

print(f"Total Income: ₹{total_income:,.2f}")
print(f"Total Expense: ₹{total_expense:,.2f}")
print(f"Net Balance: ₹{net_balance:,.2f}")

avg_income = income_data['Amount'].mean() if len(income_data) > 0 else 0
avg_expense = expense_data['Amount'].mean() if len(expense_data) > 0 else 0

print(f"\nAverage Income Transaction: ₹{avg_income:,.2f}")
print(f"Average Expense Transaction: ₹{avg_expense:,.2f}")

# Count of transactions
print(f"\nIncome Transactions: {len(income_data)}")
print(f"Expense Transactions: {len(expense_data)}")

# ==================== 5. CATEGORY ANALYSIS ====================
print("\n📂 CATEGORY ANALYSIS")
print("-" * 60)

print("\nTop 10 Expense Categories:")
expense_by_category = expense_data.groupby('Category')['Amount'].agg(['sum', 'count'])
expense_by_category.columns = ['Total', 'Count']
expense_by_category = expense_by_category.sort_values('Total', ascending=False)
print(expense_by_category.head(10))

print("\nTop 10 Subcategories (by amount):")
expense_by_subcategory = expense_data.groupby('Subcategory')['Amount'].sum().sort_values(ascending=False)
print(expense_by_subcategory.head(10))

# ==================== 6. PAYMENT MODE ANALYSIS ====================
print("\n💳 PAYMENT MODE ANALYSIS")
print("-" * 60)

mode_analysis = data.groupby('Mode')['Amount'].agg(['sum', 'count'])
mode_analysis.columns = ['Total Amount', 'Count']
print(mode_analysis)

# ==================== 7. TEMPORAL ANALYSIS ====================
print("\n📅 TEMPORAL ANALYSIS")
print("-" * 60)

print("\nExpense by Day of Week:")
expense_by_day = expense_data.groupby('day_of_week')['Amount'].sum()
day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
expense_by_day = expense_by_day.reindex([d for d in day_order if d in expense_by_day.index])
print(expense_by_day)

print("\nExpense by Month:")
expense_by_month = expense_data.groupby('month')['Amount'].sum().sort_index()
print(expense_by_month)

print("\nExpense by Hour of Day:")
expense_by_hour = expense_data.groupby('hour')['Amount'].agg(['sum', 'count'])
expense_by_hour.columns = ['Total', 'Count']
print(expense_by_hour)

# ==================== 8. DATA VISUALIZATION ====================
print("\n📊 GENERATING VISUALIZATIONS")
print("-" * 60)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle('Daily Household Transactions Dashboard', fontsize=16, fontweight='bold')

# Plot 1: Expense by Category (Top 10)
ax1 = axes[0, 0]
top_categories = expense_by_category.head(10)['Total']
top_categories.plot(kind='barh', ax=ax1, color='#E74C3C')
ax1.set_title('Top 10 Expense Categories')
ax1.set_xlabel('Amount (₹)')

# Plot 2: Income vs Expense
ax2 = axes[0, 1]
categories_ie = ['Income', 'Expense']
amounts_ie = [total_income, total_expense]
colors_ie = ['#27AE60', '#E74C3C']
ax2.bar(categories_ie, amounts_ie, color=colors_ie)
ax2.set_title('Income vs Expense Total')
ax2.set_ylabel('Amount (₹)')
for i, v in enumerate(amounts_ie):
    ax2.text(i, v, f'₹{v:,.0f}', ha='center', va='bottom', fontweight='bold')

# Plot 3: Expense Trend Over Time
ax3 = axes[1, 0]
daily_expense = expense_data.groupby('date_only')['Amount'].sum().sort_index()
ax3.plot(daily_expense.index, daily_expense.values, linewidth=2, color='#E74C3C', marker='o', markersize=3)
ax3.set_title('Daily Expense Trend')
ax3.set_xlabel('Date')
ax3.set_ylabel('Expense (₹)')
ax3.tick_params(axis='x', rotation=45)
ax3.grid(True, alpha=0.3)

# Plot 4: Payment Mode Distribution
ax4 = axes[1, 1]
mode_totals = data.groupby('Mode')['Amount'].sum().sort_values(ascending=False)
mode_totals.plot(kind='pie', ax=ax4, autopct='%1.1f%%', colors=sns.color_palette('Set2'))
ax4.set_title('Amount Distribution by Payment Mode')
ax4.set_ylabel('')

plt.tight_layout()
output_path = os.path.join(data_dir, 'transactions_analysis.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
print(f"✓ Dashboard saved to: {output_path}")

# ==================== 9. SUMMARY ====================
print("\n" + "="*60)
print("ANALYSIS COMPLETE")
print("="*60)
print(f"📁 Visualization saved: transactions_analysis.png")
print(f"📋 Total transactions analyzed: {len(data)}")
print(f"💰 Total income: ₹{total_income:,.2f}")
print(f"💸 Total expense: ₹{total_expense:,.2f}")
print(f"📊 Net balance: ₹{net_balance:,.2f}")
print("="*60)
