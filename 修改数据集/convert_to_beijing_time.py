import datetime

def convert_to_beijing_time(timestamp_ms):
    """
    将Unix时间戳（以毫秒为单位）转换为北京时间（UTC+8）。

    参数：
    - timestamp_ms: Unix时间戳（毫秒）。

    返回：
    - 北京时间 datetime 对象。
    """
    # 将毫秒转换为秒
    timestamp_s = timestamp_ms / 1000

    # 将秒转换为UTC datetime
    utc_time = datetime.datetime.utcfromtimestamp(timestamp_s)

    # 将UTC datetime转换为北京时间（UTC+8）
    beijing_time = utc_time + datetime.timedelta(hours=8)
    
    return beijing_time

def time_gap(time1, time2):
    time = time1 - time2
    print("时间差", time)


timestamp = 1575287354828  # 示例时间戳
beijing_time = convert_to_beijing_time(timestamp)
timestamp2 = 1575287353624
time = convert_to_beijing_time(timestamp2)
print("时间是：", beijing_time)
print("时间是：", time)

# time_gap(1575287352629, 1575287352641)
