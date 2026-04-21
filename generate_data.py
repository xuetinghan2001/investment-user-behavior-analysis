import pymysql
import random
from datetime import datetime, timedelta

conn = pymysql.connect(host='localhost', user='root', password='Mysql123456', database='investment_analysis')
cursor = conn.cursor()

# 清空旧数据
cursor.execute("DELETE FROM transactions")
cursor.execute("DELETE FROM users")
cursor.execute("DELETE FROM products")
conn.commit()

# 插入产品数据
products = [
    ('华泰稳健债券A', '债券基金', '低风险', 3.50),
    ('沪深300ETF', '股票基金', '高风险', 12.30),
    ('货币市场基金', '货币基金', '低风险', 2.10),
    ('科技成长混合', '混合基金', '中风险', 8.60),
    ('黄金ETF', '商品基金', '中风险', 6.20),
]
cursor.executemany("INSERT INTO products (product_name, product_type, risk_level, return_rate) VALUES (%s,%s,%s,%s)", products)

# 生成1000个用户
cities = ['上海', '苏州', '北京', '深圳', '杭州']
asset_levels = ['高净值', '中等', '低']
for i in range(1000):
    age = random.randint(22, 60)
    city = random.choice(cities)
    asset = random.choices(asset_levels, weights=[20, 45, 35])[0]
    cursor.execute("INSERT INTO users (age, city, asset_level) VALUES (%s,%s,%s)", (age, city, asset))

# 生成交易记录
conn.commit()
cursor.execute("SELECT user_id, asset_level FROM users")
users = cursor.fetchall()

start_date = datetime(2023, 1, 1)
for user_id, asset_level in users:
    if asset_level == '高净值':
        n_transactions = random.randint(5, 20)
        amount_range = (50000, 500000)
    elif asset_level == '中等':
        n_transactions = random.randint(2, 8)
        amount_range = (10000, 100000)
    else:
        n_transactions = random.randint(0, 3)
        amount_range = (1000, 20000)
    
    for _ in range(n_transactions):
        product_id = random.randint(1, 5)
        amount = round(random.uniform(*amount_range), 2)
        trade_date = start_date + timedelta(days=random.randint(0, 365))
        cursor.execute("INSERT INTO transactions (user_id, product_id, amount, trade_date) VALUES (%s,%s,%s,%s)", 
                      (user_id, product_id, amount, trade_date))

conn.commit()
cursor.execute("SELECT COUNT(*) FROM transactions")
print(f"生成交易记录：{cursor.fetchone()[0]}条")
cursor.execute("SELECT COUNT(*) FROM users")
print(f"生成用户：{cursor.fetchone()[0]}个")
conn.close()
print("数据生成完成！")
