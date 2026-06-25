# import pandas as pd

# # 读取文件
# file_path = r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\3.csv'
# data = pd.read_csv(file_path, encoding='gb18030')

# # 清理列名
# data.columns = data.columns.str.strip().str.replace('\u200b', '')

# # 转换时间列并设为索引
# data['time'] = pd.to_datetime(data['time'], format='%H-%M-%S.%f')
# data.set_index('time', inplace=True)

# # 重采样到秒级并填充
# data_second = data.resample('s').first().ffill()

# # 将目标列转为整数（例如'temperature'列）
# # 方法1：直接转换（确保无小数）
# data_second['temperature'] = data_second['temperature'].astype(int)

# # 方法2：四舍五入后转换（处理潜在小数）
# # data_second['temperature'] = data_second['temperature'].round().astype(int)

# # 保存处理后的数据
# data_second.to_csv('processed_data.csv')

# print(data_second.head())



# import pandas as pd

# # 读取CSV文件
# df = pd.read_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\3.csv', encoding='gb18030')

# # 将时间列解析为datetime类型
# df['time_datetime'] = pd.to_datetime(df['        time'], format='%H-%M-%S.%f')

# # 按时间排序确保顺序
# df = df.sort_values('time_datetime')

# # 创建秒级时间列（去除毫秒）
# df['time_sec'] = df['time_datetime'].dt.floor('s')

# # 按秒分组，取每组最后一条记录
# processed_df = df.groupby('time_sec', as_index=False).last()

# # 格式化时间列为字符串（秒级）
# processed_df['time'] = processed_df['time_sec'].dt.strftime('%H-%M-%S')

# # 删除中间列并整理列顺序
# processed_df = processed_df.drop(columns=['time_datetime', 'time_sec'])
# processed_df = processed_df[['time'] + [col for col in processed_df.columns if col != 'time']]

# # 保存处理结果
# processed_df.to_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\output1.csv', index=False)


# import pandas as pd

# # 读取CSV文件
# df = pd.read_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\3.csv', encoding='gb18030')

# # 解析时间列，强制格式并过滤错误
# df['time_datetime'] = pd.to_datetime(
#     df['        time'], 
#     format='%H-%M-%S.%f', 
#     errors='coerce'
# )
# df = df.dropna(subset=['time_datetime']).sort_values('time_datetime')

# # 生成秒级时间列并分组
# df['time_sec'] = df['time_datetime'].dt.floor('s')
# processed_df = df.groupby('time_sec', as_index=False).last()

# # 格式化为时分秒字符串
# processed_df['time'] = processed_df['time_sec'].dt.strftime('%H-%M-%S')

# # 整理并保存
# processed_df = processed_df.drop(columns=['time_datetime', 'time_sec'])
# processed_df = processed_df[['time'] + [col for col in processed_df.columns if col != 'time']]
# processed_df.to_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\output2.csv', index=False)

import pandas as pd

# 读取CSV文件
df = pd.read_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\3.csv', encoding='gb18030')

# 添加固定日期前缀，强制解析为时间
df['time_datetime'] = pd.to_datetime(
    '2025-03-04-' + df['        time'],  # 注意原列名可能有前导空格
    format='%Y-%m-%d-%H-%M-%S.%f',
    errors='coerce'
)
df = df.dropna(subset=['time_datetime']).sort_values('time_datetime')

# 生成秒级时间列并分组
df['time_sec'] = df['time_datetime'].dt.floor('s')
processed_df = df.groupby('time_sec', as_index=False).last()

# 格式化为时分秒字符串
processed_df['time'] = processed_df['time_sec'].dt.strftime('%Y-%m-%d-%H-%M-%S')

# 删除原始的时间列（列名包含前导空格）
processed_df = processed_df.drop(columns=['        time', 'time_datetime', 'time_sec'])

# 整理列顺序（确保新生成的'time'列在第一列）
processed_df = processed_df[['time'] + [col for col in processed_df.columns if col != 'time']]

# 保存结果
processed_df.to_csv(r'E:\WuX\时间序列-2\时间序列\Time-LLM-main-修改版 (1)\Time-LLM-main-修改版\dataset\温度原因-1\output4.csv', index=False)

