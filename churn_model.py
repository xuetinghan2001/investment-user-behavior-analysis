import pymysql
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import matplotlib
matplotlib.rcParams['font.family'] = ['Arial Unicode MS']
import matplotlib.pyplot as plt

conn = pymysql.connect(host='localhost', user='root', password='Mysql123456', database='investment_analysis')

df = pd.read_sql("""
SELECT u.user_id, u.age, u.city, u.asset_level,
COUNT(t.transaction_id) AS 交易次数,
COALESCE(SUM(t.amount), 0) AS 总金额,
COALESCE(MAX(t.trade_date), '2023-01-01') AS 最后交易日期,
DATEDIFF('2024-01-01', COALESCE(MAX(t.trade_date), '2023-01-01')) AS 距今天数
FROM users u
LEFT JOIN transactions t ON u.user_id = t.user_id
GROUP BY u.user_id, u.age, u.city, u.asset_level
""", conn)

df['是否流失'] = (df['距今天数'] > 90).astype(int)
df['资产等级'] = df['asset_level'].map({'高净值': 2, '中等': 1, '低': 0})

X = df[['age', '资产等级', '交易次数', '总金额', '距今天数']]
y = df['是否流失']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

acc = accuracy_score(y_test, y_pred)
print(f"模型准确率: {acc:.2%}")
print(classification_report(y_test, y_pred))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

churn_by_asset = df.groupby('asset_level')['是否流失'].mean()
ax1.bar(churn_by_asset.index, churn_by_asset.values, color=['#E91E63','#2196F3','#4CAF50'])
ax1.set_title('各资产等级流失率')
ax1.set_ylabel('流失率')

feature_importance = pd.Series(abs(model.coef_[0]), index=['年龄','资产等级','交易次数','总金额','距今天数'])
feature_importance.sort_values().plot(kind='barh', ax=ax2, color='#2196F3')
ax2.set_title('流失预测关键因素')

plt.tight_layout()
plt.savefig('/Users/hanxueting/Desktop/churn_analysis.png', dpi=150)
print("流失分析图表已保存到桌面！")
conn.close()
