import pymysql
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.family'] = ['Arial Unicode MS']

conn = pymysql.connect(host='localhost', user='root', password='Mysql123456', database='investment_analysis')

df1 = pd.read_sql("SELECT p.product_type, SUM(t.amount) AS total FROM transactions t JOIN products p ON t.product_id = p.product_id GROUP BY p.product_type ORDER BY total DESC", conn)

df2 = pd.read_sql("SELECT DATE_FORMAT(trade_date, '%Y-%m') AS month, SUM(amount) AS total FROM transactions GROUP BY month ORDER BY month", conn)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

ax1.bar(df1['product_type'], df1['total'], color=['#2196F3','#4CAF50','#FF9800','#E91E63','#9C27B0'])
ax1.set_title('产品类型交易总金额')
ax1.set_xlabel('产品类型')
ax1.set_ylabel('金额')

ax2.plot(df2['month'], df2['total'], marker='o', color='#2196F3', linewidth=2)
ax2.set_title('月度交易趋势')
ax2.set_xlabel('月份')
ax2.set_ylabel('金额')

plt.tight_layout()
plt.savefig('/Users/hanxueting/Desktop/investment_dashboard.png', dpi=150)
print("图表已保存到桌面！")
conn.close()
