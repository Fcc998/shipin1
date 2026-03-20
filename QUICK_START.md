# 快速开始指南

## 3分钟快速上手

---

## 步骤1：环境准备

### 安装Python
确保已安装 Python 3.8 或更高版本：
```bash
python --version
# 或
python3 --version
```

### 安装依赖库
```bash
pip install pandas numpy matplotlib
```

---

## 步骤2：获取代码和数据

### 方式一：使用示例数据（推荐新手）
```bash
# 1. 进入项目目录
cd d:\code\exam18\shipin1

# 2. 直接运行分析脚本（自动生成示例数据）
python video_analysis.py
```

### 方式二：使用真实数据
```bash
# 1. 准备你的数据文件（CSV格式）
# 确保包含字段：用户ID,视频ID,观看时长（秒）,完播状态,发布时间,视频类别

# 2. 将数据文件命名为 video_views.csv
# 参考格式：
# 用户ID,视频ID,观看时长（秒）,完播状态,发布时间,视频类别
# user_0001,video_001,25,是,2024-01-15 14:30:00,娱乐

# 3. 运行分析
python video_analysis.py
```

---

## 步骤3：查看分析结果

### 控制台输出示例：
```
============================================================
短视频平台用户观看数据分析工具
============================================================

数据处理完成：
- 原始记录数：10000
- 有效记录数：9000
- 过滤比例：10.00%

各类别平均完播率：
视频类别  总播放量  完播量  完播率（%）
    娱乐     3000    1200        40.00
    生活     3500    1260        36.00
    知识     2500    1000        40.00

每周播放量及周环比变化：
周  周播放量  周环比变化（%）
1      1500              NaN
2      1800            20.00
3      2100            16.67
4      1900            -9.52
5      1700           -10.53

可视化图表已保存为：daily_views_trend.png

============================================================
分析完成！
============================================================
```

### 生成的文件：
1. **daily_views_trend.png** - 可视化图表
2. **video_views.csv** - 示例数据（如使用方式一）

---

## 步骤4：解读可视化图表

### 图表组成：
| 元素 | 说明 |
|------|------|
| 🟦 蓝色柱状图 | 娱乐类每日播放量 |
| 🟩 绿色柱状图 | 生活类每日播放量 |
| 🟨 黄色柱状图 | 知识类每日播放量 |
| 🔴 红色折线 | 每日总播放量趋势 |

### 图表解读要点：
1. **柱状图高度** → 当日该类别播放量
2. **堆叠总高度** → 当日总播放量
3. **折线趋势** → 播放量增长/下降趋势
4. **颜色占比** → 各类别贡献度

---

## 步骤5：自定义分析

### 修改分析参数（编辑 video_analysis.py）：

```python
# 1. 修改无效观看阈值（第22行）
valid_views = views_df[views_df["观看时长（秒）"] >= 5].copy()  # 改为5秒

# 2. 修改图表尺寸（第125行）
fig, ax1 = plt.subplots(figsize=(16, 9))  # 改为16:9宽屏

# 3. 修改配色方案（第129行）
daily_category_pivot.plot(kind="bar", stacked=True, ax=ax1, alpha=0.7, colormap="Set2")

# 4. 修改输出文件名（第142行）
plt.savefig("my_analysis.png", dpi=300, bbox_inches="tight")
```

### 添加自定义分析：

```python
# 在main()函数末尾添加自定义分析
def main():
    # ... 原有代码 ...
    
    # 自定义：输出Top3热门类别
    print("\n热门类别排名：")
    print(category_stats.sort_values("总播放量", ascending=False).head(3))
```

---

## 常见问题解答

### Q1: 运行时提示"找不到文件"？
**A**: 确保 `video_views.csv` 在当前目录，或使用绝对路径：
```python
valid_data = load_and_process_data("C:/data/my_data.csv")
```

### Q2: 中文显示乱码？
**A**: 在脚本开头添加：
```python
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False
```

### Q3: 如何只运行部分分析？
**A**: 注释不需要的模块：
```python
# 只运行数据处理和完播率计算
valid_data = load_and_process_data("video_views.csv")
category_stats = calculate_category_completion_rate(valid_data)

# 跳过可视化
# create_visualization(daily_stats, valid_data)
```

### Q4: 如何导出分析结果？
**A**: 添加导出代码：
```python
# 导出类别统计
category_stats.to_csv("category_stats.csv", index=False, encoding="utf-8-sig")

# 导出每日趋势
daily_stats.to_csv("daily_trends.csv", index=False, encoding="utf-8-sig")
```

---

## 进阶使用：交互式分析

### 使用 Jupyter Notebook
```bash
# 安装Jupyter
pip install jupyter

# 启动Notebook
jupyter notebook

# 创建新Notebook，输入以下代码
import video_analysis as va
valid_data = va.load_and_process_data("video_views.csv")
category_stats = va.calculate_category_completion_rate(valid_data)

# 交互式查看数据
category_stats
```

---

## 进阶使用：批量处理

```python
import os
import video_analysis as va

# 批量处理目录下的所有CSV文件
data_dir = "data_files/"
for filename in os.listdir(data_dir):
    if filename.endswith(".csv"):
        print(f"\n处理文件：{filename}")
        file_path = os.path.join(data_dir, filename)
        valid_data = va.load_and_process_data(file_path)
        category_stats = va.calculate_category_completion_rate(valid_data)
        
        # 保存结果
        category_stats.to_csv(f"result_{filename}", index=False)
```

---

## 下一步学习

1. **深入理解指标** → 阅读 `README.md` 中的"结果解读"
2. **学习API使用** → 查看 `API_DOC.md`
3. **优化内容策略** → 参考"运营策略建议"章节
4. **扩展功能** → 尝试添加用户留存、地域分析等功能

---

## 获取帮助

- 查看项目文档：`README.md`、`API_DOC.md`
- 检查示例代码：`video_analysis.py`
- 运行示例：直接执行 `python video_analysis.py` 查看完整流程

恭喜！您已完成快速入门，可以开始分析您的视频数据了！🎉