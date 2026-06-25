
import csv

# 读取文本文件并按秒分组数据
def read_and_group_data(txt_filepath):
    with open(txt_filepath, 'r') as file:
        lines = file.readlines()

    grouped_data = []
    current_second = None
    second_data = []

    for line in lines:
        timestamp, _ = line.strip().split(',', 1)
        # 提取时间戳中的秒数
        timestamp_second = timestamp.split(':')[-1]

        if timestamp_second != current_second:
            if current_second is not None:
                grouped_data.append(second_data)
            current_second = timestamp_second
            second_data = [line.strip()]
        else:
            second_data.append(line.strip())

    # 添加最后一组数据
    if second_data:
        grouped_data.append(second_data)

    return grouped_data

# 扩充每一秒的数据到30条
def expand_data_to_30_per_second(grouped_data):
    expanded_data = []
    for second_data in grouped_data:
        # 如果数据少于20条，则复制最后一个数据
        if len(second_data) < 20:
            last_data = second_data[-1]
            while len(second_data) < 30:
                second_data.append(last_data)
        else:
            # 如果数据达到或超过20条，则每两行之间插入一行
            for i in range(len(second_data)):
                expanded_data.append(second_data[i])
                if i < len(second_data) - 1 and i % 2 == 0:
                    expanded_data.append(second_data[i])
        expanded_data.extend(second_data)
    return expanded_data

# 写入CSV文件
def write_to_csv(csv_filepath, data):
    with open(csv_filepath, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerows([line.split(',') for line in data])

# 主函数
if __name__ == "__main__":
    txt_filepath = r'D:\Users\sy2\Desktop\文档\3D-Printing-Data-master\自制数据集\正常-1\正常-1.txt'  # 替换为你的txt文件路径
    csv_filepath = r'D:\Users\sy2\Desktop\文档\3D-Printing-Data-master\自制数据集\正常-1\正常-1.csv'  # 输出csv文件路径

    grouped_data = read_and_group_data(txt_filepath)
    expanded_data = expand_data_to_30_per_second(grouped_data)
    write_to_csv(csv_filepath, expanded_data)
