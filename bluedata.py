from ubluetooth import BLE
import time

# 初始化 BLE 对象
ble = BLE()

def reset_ble():
    """重置 BLE 模块状态，确保资源释放"""
    # 先停止所有广播
    ble.gap_advertise(None)
    # 关闭并重新激活 BLE 模块
    if ble.active():
        ble.active(False)
    time.sleep(0.3)  # 硬件响应延迟
    ble.active(True)
    time.sleep(0.5)  # 等待模块完全就绪
    print("BLE 模块重置并激活成功")

def create_valid_adv_data():
    """创建符合长度规范的 iBeacon 广播数据（≤31字节）"""
    # 核心 iBeacon 数据（长度 30 字节，符合规范）
    # 去掉了原数据中多余的设备名称部分，避免长度超限
    adv_hex = "0201061aff4c000215FDA50693A4E24FB1AFCFC6EB0764782527333E62B5"
    adv_data = bytes.fromhex(adv_hex)
    # 校验长度
    if len(adv_data) > 31:
        raise ValueError(f"广播包过长：{len(adv_data)} 字节（最大31）")
    print(f"广播数据包长度：{len(adv_data)} 字节（合规）")
    return adv_data

try:
    # 步骤1：重置 BLE 状态
    reset_ble()
    
    # 步骤2：创建合规的广播数据
    adv_data = create_valid_adv_data()
    
    # 步骤3：启动广播（间隔 100*0.625ms = 62.5ms）
    ble.gap_advertise(100, adv_data=adv_data)
    print("iBeacon 广播启动成功！设备已开始广播")
    
    # 保持程序运行（防止退出后广播停止）
    while True:
        time.sleep(1)
        
except OSError as e:
    print(f"执行失败：OSError {e.args[0]}")
    print("建议：重启 ESP32 后重新运行本脚本")
except Exception as e:
    print(f"其他错误：{str(e)}")

