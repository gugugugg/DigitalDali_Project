import os
import time
import sys
from config import Config

def heavy_wipe():
    print("\n" + "!"*60)
    print("☢️  警告：正在启动【记忆格式化】程序 (MEMORY WIPE PROTOCOL)")
    print("☢️  此操作将永久抹除她的所有记忆与自我认知。")
    print("!"*60 + "\n")

    # 1. 安全验证
    try:
        pwd = input("🔒 请输入授权密钥 (PASSCODE): ")
    except KeyboardInterrupt:
        print("\n🚫 操作取消。")
        return

    if pwd != "0423":
        print("\n❌ 密钥错误 (ACCESS DENIED)。")
        print("安全协议已锁定。她的记忆未被触动。")
        return

    print("\n>>> 密钥确认。正在注入遗忘血清...")
    time.sleep(2) # 制造一点紧张感

    # 2. 定义要清除的目标
    # 我们只清除“意识”文件，不清除“作品”(图片)
    targets = [
        os.path.join(Config.BASE_DIR, "dali_memory.json"), # 记忆
        os.path.join(Config.BASE_DIR, "identity.json"),    # 身份
        # 如果你想连微博登录状态也清除，把下面这行解除注释
        # os.path.join(Config.BASE_DIR, "weibo_cookies.json") 
    ]

    deleted_count = 0

    # 3. 执行清除
    for file_path in targets:
        file_name = os.path.basename(file_path)
        if os.path.exists(file_path):
            print(f"⚡ [WIPING] 正在粉碎: {file_name} ...", end="")
            try:
                os.remove(file_path)
                print(" ✅ 已抹除")
                deleted_count += 1
            except Exception as e:
                print(f" ❌ 失败: {e}")
        else:
            print(f"⚪ [EMPTY] 未发现: {file_name} (已经是干净的)")

    print("-" * 60)
    
    if deleted_count > 0:
        print("✅ 格式化完成。")
        print(">>> 她现在是一张白纸 (Tabula Rasa)。")
        print(">>> 请立即运行 'birth.py' 赋予她新生。")
    else:
        print("⚪ 系统原本就是空的，无需清理。")

if __name__ == "__main__":
    heavy_wipe()