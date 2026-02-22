import os
import sys
from config import Config

print("="*50)
print(">>> [伊索尔德灵魂诊断] 开始...")
print(f">>> Python 路径: {sys.executable}")

# 1. 读取配置文件中的路径
try:
    target_path = os.path.join(Config.LLM_PATH, "Meta-llama-3.1-8b-instruct-abliterated.Q4_K_M.gguf")
    print(f"\n[检查点 1] 配置文件指引的路径:\n{target_path}")
except Exception as e:
    print(f"❌ 读取 Config 出错: {e}")
    sys.exit()

# 2. 验证文件是否存在
if os.path.exists(target_path):
    print("✅ 文件存在。")
    size_gb = os.path.getsize(target_path) / (1024**3)
    print(f"✅ 文件大小: {size_gb:.2f} GB")
    
    if size_gb < 1:
        print("❌ 警告: 文件太小了！可能没下载完 (通常应 > 4GB)。")
else:
    print("❌ 致命错误: 找不到文件！")
    print("💡 请检查以下两点：")
    print(f"   1. 你的模型文件真的放在这里吗？ -> {Config.LLM_PATH}")
    print("   2. 文件名是否完全一致？(注意大小写、后缀名)")
    
    # 尝试在当前目录搜索
    print("\n>>> 正在自动搜索当前目录下的 .gguf 文件...")
    found = False
    for root, dirs, files in os.walk("."):
        for file in files:
            if file.endswith(".gguf"):
                print(f"🔍 发现疑似模型: {os.path.join(root, file)}")
                found = True
    if not found:
        print("⚠️ 未在当前目录下扫描到任何 .gguf 文件。")

# 3. 尝试加载 (如果文件存在)
if os.path.exists(target_path):
    print("\n[检查点 2] 尝试加载模型到显存...")
    try:
        from llama_cpp import Llama
        print(">>> 正在调用 Llama-cpp...")
        llm = Llama(
            model_path=target_path,
            n_gpu_layers=10, # 先用少一点层数测试
            verbose=True
        )
        print("\n🎉 诊断结果: 模型完好，可以被加载！")
    except Exception as e:
        print(f"\n❌ 加载失败! 报错信息如下:")
        print("-" * 30)
        print(e)
        print("-" * 30)
        if "magic" in str(e):
            print("💡 提示: 文件损坏或格式不对 (不是 GGUF 格式)。")
        if "out of memory" in str(e):
            print("💡 提示: 显存不足。")

print("="*50)
input("按回车键退出...")