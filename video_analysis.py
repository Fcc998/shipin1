import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

def load_and_process_data(file_path):
    """
    加载并处理观看数据
    """
    # 加载数据
    views_df = pd.read_csv(file_path)
    
    # 转换日期格式
    views_df["发布时间"] = pd.to_datetime(views_df["发布时间"])
    
    # 过滤无效观看（观看时长≥3秒）
    valid_views = views_df[views_df["观看时长（秒）"] >= 3].copy()
    
    print(f"数据处理完成：")
    print(f"- 原始记录数：{len(views_df)}")
    print(f"- 有效记录数：{len(valid_views)}")
    print(f"- 过滤比例：{((len(views_df)-len(valid_views))/len(views_df)*100):.2f}%")
    
    return valid_views

def calculate_category_completion_rate(valid_views):
    """
    按类别计算平均完播率
    """
    category_stats = valid_views.groupby("视频类别").apply(
        lambda x: pd.Series({
            "总播放量": len(x),
            "完播量": (x["完播状态"] == "是").sum(),
            "完播率（%）": round((x["完播状态"] == "是").sum() / len(x) * 100, 2)
        })
    ).reset_index()
    
    print("\n各类别平均完播率：")
    print(category_stats.to_string(index=False))
    
    return category_stats

def calculate_daily_and_weekly_trends(valid_views):
    """
    计算每日播放量和周环比变化
    """
    # 提取日期
    valid_views["发布日期"] = valid_views["发布时间"].dt.date
    daily_views = valid_views.groupby("发布日期").size().reset_index(name="每日播放量")
    daily_views["发布日期"] = pd.to_datetime(daily_views["发布日期"])
    daily_views = daily_views.sort_values("发布日期")
    
    # 计算周播放量和环比变化
    daily_views["周"] = daily_views["发布日期"].dt.isocalendar().week
    weekly_views = daily_views.groupby("周")["每日播放量"].sum().reset_index(name="周播放量")
    weekly_views["周环比变化（%）"] = round(weekly_views["周播放量"].pct_change() * 100, 2)
    
    print("\n每周播放量及周环比变化：")
    print(weekly_views.to_string(index=False))
    
    return daily_views, weekly_views

def create_visualization(daily_views, valid_views):
    """
    创建组合可视化图表
    """
    # 设置中文字体支持
    plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
    plt.rcParams['axes.unicode_minus'] = False
    
    # 准备可视化数据
    valid_views["发布日期"] = valid_views["发布时间"].dt.date
    daily_category = valid_views.groupby(["发布日期", "视频类别"]).size().reset_index(name="播放量")
    
    # 创建透视表 - 使用字符串日期避免pandas日期索引问题
    daily_category["发布日期_str"] = daily_category["发布日期"].astype(str)
    daily_category_pivot = daily_category.pivot(
        index="发布日期_str", 
        columns="视频类别", 
        values="播放量"
    ).fillna(0)
    
    # 计算每日总播放量
    daily_total = daily_category_pivot.sum(axis=1)
    x_pos = np.arange(len(daily_total))
    dates = daily_category_pivot.index.tolist()
    
    # 创建组合图表
    fig, ax1 = plt.subplots(figsize=(14, 8))
    
    # 堆叠柱状图：每日各类别播放量
    daily_category_pivot.plot(
        kind="bar", 
        stacked=True, 
        ax=ax1, 
        alpha=0.7, 
        colormap="viridis"
    )
    
    # 折线图：每日总播放量
    ax1.plot(
        x_pos, 
        daily_total.values, 
        color="red", 
        marker="o", 
        linewidth=2, 
        label="总播放量"
    )
    
    # 图表美化
    ax1.set_xticks(x_pos)
    ax1.set_xticklabels(
        dates, 
        rotation=45, 
        ha="right"
    )
    ax1.set_title("每日播放量趋势及类别分布", fontsize=16)
    ax1.set_xlabel("发布日期", fontsize=12)
    ax1.set_ylabel("播放量", fontsize=12)
    ax1.legend(loc="upper left")
    
    plt.tight_layout()
    plt.savefig("daily_views_trend.png", dpi=300, bbox_inches="tight")
    print("\n可视化图表已保存为：daily_views_trend.png")
    
    return fig

def generate_sample_data():
    """
    生成示例数据用于测试
    """
    np.random.seed(42)
    
    # 生成视频信息
    num_videos = 100
    video_df = pd.DataFrame({
        "视频ID": [f"video_{i:03d}" for i in range(num_videos)],
        "视频时长": np.random.randint(10, 301, num_videos),
        "视频类别": np.random.choice(["生活", "知识", "娱乐"], num_videos)
    })
    
    # 生成观看记录
    num_views = 10000
    views_df = pd.DataFrame({
        "用户ID": [f"user_{i:04d}" for i in np.random.randint(1, 1000, num_views)],
        "视频ID": np.random.choice(video_df["视频ID"], num_views),
        "观看时长（秒）": np.concatenate([
            np.random.randint(0, 3, int(num_views * 0.1)),  # 10%无效观看
            np.random.randint(3, 300, int(num_views * 0.9))  # 90%有效观看
        ]),
        "发布时间": [
            datetime.now() - timedelta(days=np.random.randint(0, 30)) 
            for _ in range(num_views)
        ]
    })
    
    # 计算完播状态（观看时长≥视频时长则完播）
    views_df = views_df.merge(
        video_df[["视频ID", "视频类别", "视频时长"]], 
        on="视频ID", 
        how="left"
    )
    views_df["完播状态"] = np.where(
        views_df["观看时长（秒）"] >= views_df["视频时长"], 
        "是", 
        "否"
    )
    
    # 保存数据
    views_df[["用户ID", "视频ID", "观看时长（秒）", "完播状态", "发布时间", "视频类别"]].to_csv(
        "video_views.csv", 
        index=False,
        encoding="utf-8"
    )
    
    print("示例数据已生成：video_views.csv")

def main():
    """
    主函数：执行完整分析流程
    """
    print("=" * 60)
    print("短视频平台用户观看数据分析工具")
    print("=" * 60)
    
    # 生成或加载数据
    import os
    if not os.path.exists("video_views.csv"):
        print("\n未找到数据文件，将生成示例数据...")
        generate_sample_data()
    
    # 加载并处理数据
    valid_views = load_and_process_data("video_views.csv")
    
    # 计算各类别完播率
    category_stats = calculate_category_completion_rate(valid_views)
    
    # 计算每日和每周趋势
    daily_views, weekly_views = calculate_daily_and_weekly_trends(valid_views)
    
    # 创建可视化
    create_visualization(daily_views, valid_views)
    
    print("\n" + "=" * 60)
    print("分析完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()