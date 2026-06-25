import json
import csv

# JSON文件路径
json_file_path = "/data/时间序列/开源数据集/3d打印数据集/interface_unstick_s.json"  # 替换为您的JSON文件路径

# CSV文件路径
csv_file_path = "/data/时间序列/开源数据集/3d打印数据集/interface_unstick_s.csv"

# 将数据写入CSV文件

with open(csv_file_path, 'w', newline='') as csv_file:
    writer = None  # 初始化writer变量
    
    # 从JSON文件中读取数据
    with open(json_file_path, 'r') as json_file:
        # 逐行读取文件
        for line in json_file:
            try:
                # 尝试解析每一行作为单独的JSON对象
                data_json = json.loads(line)
                
                # 提取有用信息
                useful_data = {
                    "status": data_json.get("status", ""),
                    "time": data_json.get("time", 0),
                    "xyz_x": data_json.get("coords", {}).get("xyz", [0])[0],
                    "xyz_y": data_json.get("coords", {}).get("xyz", [0])[1],
                    "xyz_z": data_json.get("coords", {}).get("xyz", [0])[2],
                    "extr": data_json.get("coords", {}).get("extr", [0])[0],
                    "bed_temp": data_json.get("temps", {}).get("bed", {}).get("current", 0),
                    "head_temp": data_json.get("temps", {}).get("heads", {}).get("current", [0])[0],
                    "MCU_temp": data_json.get("temps", {}).get("extra", [{}])[0].get("temp", 0),
                    "currentLayer": data_json.get("currentLayer", 0),
                    "currentLayerTime": data_json.get("currentLayerTime", 0),
                    "fractionPrinted": data_json.get("fractionPrinted", 0),
                    "printDuration": data_json.get("printDuration", 0),
                    "timesLeft_file": data_json.get("timesLeft", {}).get("file", 0),
                    "timesLeft_filament": data_json.get("timesLeft", {}).get("filament", 0),
                    "timesLeft_layer": data_json.get("timesLeft", {}).get("layer", 0),
                    "timestamp": data_json.get("timestamp", 0),
                    "OT": 4
                }
                
                # 如果是第一次写入，初始化DictWriter并写入头部
                if writer is None:
                    writer = csv.DictWriter(csv_file, fieldnames=useful_data.keys())
                    writer.writeheader()
                
                # 写入提取的数据
                writer.writerow(useful_data)
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON line: {e}")

print(f"Data has been written to {csv_file_path}")