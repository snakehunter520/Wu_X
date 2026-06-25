import json


# 打开原始的JSONL文件
with open('/data/时间序列/开源数据集/retraction_05/retraction_05.json', 'r', encoding='utf-8') as infile:
    # 创建新的JSONL文件
    with open('/data/时间序列/开源数据集/retraction_05/retraction_05_s.json', 'w', encoding='utf-8') as outfile:
        for i, line in enumerate(infile):
            if i % 83 == 0:  # 检查是否是每隔83行
                json_object = json.loads(line.strip())  # 解析JSON对象
                outfile.write(json.dumps(json_object) + '\n')  # 写入新文件
