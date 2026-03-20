# API 文档

## 模块概述

本分析工具包含以下核心模块：

---

## 1. 数据处理模块

### load_and_process_data(file_path)

**功能**：加载并预处理观看数据

**参数**：
- `file_path` (str): 数据文件路径（CSV格式）

**返回**：
- `valid_views` (DataFrame): 过滤后的有效观看数据

**示例**：
```python
from video_analysis import load_and_process_data

# 加载数据
valid_data = load_and_process_data("video_views.csv")
```

**输出**：
```
数据处理完成：
- 原始记录数：10000
- 有效记录数：9000
- 过滤比例：10.00%
```

---

### calculate_category_completion_rate(valid_views)

**功能**：按视频类别计算平均完播率

**参数**：
- `valid_views` (DataFrame): 有效观看数据

**返回**：
- `category_stats` (DataFrame): 各类别统计结果（总播放量、完播量、完播率）

**示例**：
```python
from video_analysis import calculate_category_completion_rate

# 计算各类别完播率
category_stats = calculate_category_completion_rate(valid_data)
```

**输出格式**：
| 视频类别 | 总播放量 | 完播量 | 完播率（%） |
|----------|----------|--------|--------------|
| 娱乐     | 3000     | 1200   | 40.00        |
| 生活     | 3500     | 1260   | 36.00        |
| 知识     | 2500     | 1000   | 40.00        |

---

## 2. 统计分析模块

### calculate_daily_and_weekly_trends(valid_views)

**功能**：计算每日播放量和周环比变化

**参数**：
- `valid_views` (DataFrame): 有效观看数据

**返回**：
- `daily_views` (DataFrame): 每日播放量统计
- `weekly_views` (DataFrame): 每周播放量及环比变化

**示例**：
```python
from video_analysis import calculate_daily_and_weekly_trends

# 计算趋势
daily_stats, weekly_stats = calculate_daily_and_weekly_trends(valid_data)
```

**输出格式**：
| 周 | 周播放量 | 周环比变化（%） |
|----|----------|------------------|
| 1  | 1500     | NaN              |
| 2  | 1800     | 20.00            |
| 3  | 2100     | 16.67            |

---

## 3. 可视化模块

### create_visualization(daily_views, valid_views)

**功能**：创建组合可视化图表（堆叠柱状图+折线图）

**参数**：
- `daily_views` (DataFrame): 每日播放量统计
- `valid_views` (DataFrame): 有效观看数据

**返回**：
- `fig` (matplotlib.figure.Figure): 生成的图表对象

**示例**：
```python
from video_analysis import create_visualization

# 创建可视化
fig = create_visualization(daily_stats, valid_data)
```

**输出**：
- 保存图表文件：`daily_views_trend.png`

---

## 4. 数据生成模块

### generate_sample_data()

**功能**：生成示例测试数据

**参数**：无

**返回**：无（直接保存为CSV文件）

**示例**：
```python
from video_analysis import generate_sample_data

# 生成示例数据
generate_sample_data()
```

**输出**：
- 生成数据文件：`video_views.csv`
- 包含100个视频、10000条观看记录

---

## 完整使用示例

```python
import video_analysis as va

# 1. 生成示例数据（可选）
va.generate_sample_data()

# 2. 加载并处理数据
valid_data = va.load_and_process_data("video_views.csv")

# 3. 计算各类别完播率
category_stats = va.calculate_category_completion_rate(valid_data)

# 4. 计算趋势分析
daily_stats, weekly_stats = va.calculate_daily_and_weekly_trends(valid_data)

# 5. 创建可视化
fig = va.create_visualization(daily_stats, valid_data)
```

---

## 数据格式要求

### 输入数据格式（CSV）

必须包含以下字段：

| 字段名         | 类型         | 必填 | 说明                                   |
|----------------|--------------|------|----------------------------------------|
| 用户ID         | 字符串       | 是   | 用户唯一标识                           |
| 视频ID         | 字符串       | 是   | 视频唯一标识                           |
| 观看时长（秒） | 整数         | 是   | 用户实际观看时长（≥0）                  |
| 完播状态       | 字符串（是/否） | 是   | 用户是否观看完整视频                     |
| 发布时间       | 日期时间     | 是   | 视频发布时间（支持多种格式）            |
| 视频类别       | 字符串       | 是   | 视频所属类别                           |

### 支持的日期格式示例：
- `2024-01-15 14:30:00`
- `2024/01/15 2:30 PM`
- `15-01-2024 14:30`

---

## 配置参数说明

### 可配置参数（在代码中修改）：

| 参数名称 | 默认值 | 说明 |
|---------|--------|------|
| 无效观看阈值 | 3秒 | 观看时长小于此值视为无效观看 |
| 随机种子 | 42 | 示例数据生成的随机种子 |
| 示例视频数量 | 100 | 生成示例数据时的视频数 |
| 示例观看记录数 | 10000 | 生成示例数据时的观看记录数 |
| 图表尺寸 | (14, 8) | 可视化图表的尺寸 |
| 图表分辨率 | 300 DPI | 保存图片的分辨率 |

### 修改示例：
```python
# 修改无效观看阈值为5秒
valid_views = views_df[views_df["观看时长（秒）"] >= 5].copy()
```

---

## 错误处理

### 常见错误及解决方案：

1. **FileNotFoundError**:
   - 错误信息：`[Errno 2] No such file or directory: 'video_views.csv'`
   - 解决方案：确保数据文件存在或调用`generate_sample_data()`生成示例数据

2. **KeyError**:
   - 错误信息：`"['发布时间'] not in index"`
   - 解决方案：检查CSV文件是否包含所有必填字段

3. **ValueError**:
   - 错误信息：`could not convert string to Timestamp`
   - 解决方案：检查"发布时间"字段的日期格式是否正确

4. **ZeroDivisionError**:
   - 错误信息：`division by zero`
   - 解决方案：确保数据集中存在有效观看记录

---

## 性能优化建议

### 大数据量处理（>100万条记录）：

1. **分块加载**：
```python
# 分批读取大文件
chunk_size = 10000
chunks = []
for chunk in pd.read_csv("large_file.csv", chunksize=chunk_size):
    chunks.append(chunk[chunk["观看时长（秒）"] >= 3])
valid_views = pd.concat(chunks)
```

2. **数据类型优化**：
```python
# 优化数据类型减少内存占用
views_df["用户ID"] = views_df["用户ID"].astype("category")
views_df["视频类别"] = views_df["视频类别"].astype("category")
```

3. **使用数据库**：
```python
# 使用SQLite存储和查询大数据
import sqlite3
conn = sqlite3.connect('video_data.db')
views_df.to_sql('views', conn, if_exists='replace')
valid_views = pd.read_sql("SELECT * FROM views WHERE 观看时长（秒） >= 3", conn)
```

---

## 扩展开发指南

### 添加新的分析指标：

```python
def calculate_user_retention(valid_views):
    """新增：计算用户留存率"""
    # 实现逻辑
    pass
```

### 支持新的可视化类型：

```python
def create_category_distribution(valid_views):
    """新增：创建类别分布饼图"""
    # 实现逻辑
    pass
```

---

## 版本历史

| 版本 | 日期 | 更新内容 |
|------|------|----------|
| 1.0 | 2024-01-15 | 初始版本，包含核心分析功能 |
| 1.1 | 2024-01-20 | 添加示例数据生成模块 |
| 1.2 | 2024-01-25 | 优化性能和错误处理 |

---

## 联系方式

如有问题或建议，请联系：
- 邮箱：support@example.com
- 文档版本：1.2
- 最后更新：2024-01-25