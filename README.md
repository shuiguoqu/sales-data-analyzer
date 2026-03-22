# Sales Data Analyzer

一个基于 Python 的销售数据分析脚本，用于分析电商订单数据并生成可视化报表。

## 功能

- 读取 CSV 格式的订单数据
- 按月统计销售趋势
- 按商品类别统计销售额占比
- 统计高消费客户 Top 10
- 生成可视化图表（柱状图、饼图、折线图）

## 使用方法

```bash
pip install pandas matplotlib
python analyze.py
```

## 数据格式

`orders.csv` 包含以下字段：
- order_id: 订单编号
- customer_name: 客户姓名
- product: 商品名称
- category: 商品类别
- quantity: 数量
- price: 单价
- order_date: 下单日期
- status: 订单状态（已完成/已取消/已退款）

## 输出

- 控制台输出统计摘要
- `report.png` 包含 4 个子图的可视化报表
