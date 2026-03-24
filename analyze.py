#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Sales Data Analyzer - 电商销售数据分析与可视化
读取订单CSV数据，生成统计报告和可视化图表
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'Arial']
matplotlib.rcParams['axes.unicode_minus'] = False


def load_data(filepath):
    """加载订单数据"""
    df = pd.read_csv(filepath)
    df['order_date'] = pd.to_datetime(df['order_date'], format='%Y/%m/%d')
    return df


def filter_valid_orders(df):
    """过滤有效订单（排除已取消和已退款的订单）"""
    valid = df[(df['status'] != '已取消') & (df['status'] != '已退款')]
    return valid


def calc_monthly_sales(df):
    """按月统计销售额"""
    df = df.copy()
    df['total'] = df['quantity'] * df['price']
    df['month'] = df['order_date'].dt.to_period('M')
    monthly = df.groupby('month')['total'].sum()
    return monthly


def calc_category_sales(df):
    """按类别统计销售额"""
    df = df.copy()
    df['total'] = df['quantity'] * df['price']
    category = df.groupby('category')['total'].sum()
    category = category.sort_values(ascending=False)
    return category


def calc_top_customers(df, top_n=10):
    """统计消费额 Top N 客户"""
    df = df.copy()
    df['total'] = df['quantity'] * df['price']
    customers = df.groupby('customer_name')['total'].sum().sort_values(ascending=False)
    return customers.head(top_n)


def calc_daily_trend(df):
    """计算每日订单量趋势"""
    daily = df.groupby('order_date').size()
    return daily


def generate_report(df):
    """生成可视化报表"""
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('电商销售数据分析报表', fontsize=16, fontweight='bold')
    
    # 子图1: 按类别销售额柱状图
    cat_sales = calc_category_sales(df)
    ax1 = axes[0][0]
    cat_sales.plot(kind='bar', ax=ax1, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
    ax1.set_title('各类别销售额')
    ax1.set_xlabel('商品类别')
    ax1.set_ylabel('销售额（元）')
    ax1.tick_params(axis='x', rotation=45)
    plt.setp(ax1.get_xticklabels(), ha='right')
    
    # 子图2: 类别销售额占比饼图
    ax2 = axes[0][1]
    cat_sales.plot(kind='pie', ax=ax2, autopct='%1.1f%%', startangle=90)
    ax2.set_ylabel('')
    ax2.set_title('销售额占比')
    
    # 子图3: Top 10 客户
    top_custs = calc_top_customers(df)
    ax3 = axes[1][0]
    top_custs.plot(kind='barh', ax=ax3, color='#45B7D1')
    ax3.set_title('Top 10 客户消费额')
    ax3.set_xlabel('消费额（元）')
    
    # 子图4: 月度销售趋势
    monthly = calc_monthly_sales(df)
    ax4 = axes[1][1]
    monthly.plot(ax=ax4, marker='o', color='#FF6B6B')
    ax4.set_title('月度销售趋势')
    ax4.set_xlabel('月份')
    ax4.set_ylabel('销售额（元）')
    
    plt.tight_layout()
    plt.savefig('report.png', dpi=150, bbox_inches='tight')
    print("图表已保存到 report.png")


def print_summary(df):
    """打印统计摘要"""
    valid_df = filter_valid_orders(df).copy()
    valid_df['total'] = valid_df['quantity'] * valid_df['price']
    
    print("=" * 50)
    print("       电商销售数据分析摘要")
    print("=" * 50)
    print(f"总订单数: {len(df)}")
    print(f"有效订单数: {len(valid_df)}")
    print(f"已取消/退款订单数: {len(df) - len(valid_df)}")
    print(f"总销售额: ¥{valid_df['total'].sum():,.2f}")
    print(f"平均订单金额: ¥{valid_df['total'].mean():,.2f}")
    print(f"客户总数: {valid_df['customer_name'].nunique()}")
    print()
    
    print("各类别销售额:")
    cat_sales = calc_category_sales(valid_df)
    for cat, sales in cat_sales.items():
        print(f"  {cat}: ¥{sales:,.2f}")
    print()
    
    print("Top 10 客户:")
    top_custs = calc_top_customers(valid_df)
    for name, amount in top_custs.items():
        print(f"  {name}: ¥{amount:,.2f}")


def main():
    print("正在加载数据...")
    df = load_data('orders.csv')
    
    print_summary(df)
    generate_report(df)


if __name__ == '__main__':
    main()
