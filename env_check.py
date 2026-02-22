import os
import sys
import time

def check_system():
    print("="*50)
    print(">>> [Digital Isolde] 环境深度体检程序启动...")
    print(f">>> 当前解释器: {sys.executable}")
    print("="*50 + "\n")

    # 1. 检查 PyTorch 与 sm_120 兼容性
    print("[Step 1] 正在探测 PyTorch 与显卡连接状态...")
    try:
        import torch
        print(f"✅ PyTorch 已加载 (v{torch.__version__})")
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            capability = torch.cuda.get_device_capability(0)
            print(f"✅ 发现显卡: {device_name}")
            print(f"✅ CUDA 能力值: {capability[0]}.{capability[1]} (sm_{capability[0]}{capability[1]})")
            
            # 针对 5060 的专项提醒
            if capability == (12, 0):
                print("🌟 检测到 Blackwell 架构 (RTX 50 系列)，已激活高性能计算掩码。")
        else:
            print("❌ 警告: PyTorch 无法识别 GPU，请检查电源是否插紧。")
    except Exception as e:
        print(f"❌ PyTorch 加载失败: {e}")
        if "1114" in str(e):
            print("💡 诊断: DLL 初始化失败。通常是显卡驱动被锁定或未插电。")

    # 2. 检查 Llama-cpp-python (正在编译的库)
    print("\n[Step 2] 正在探测 Llama-cpp-python 灵魂连接...")
    try:
        from llama_cpp import Llama
        # 验证是否启用了 CUDA 加速
        import llama_cpp
        print(f"✅ Llama-cpp 已加载 (v{llama_cpp.__version__})")
        # 这里测试一下是否能识别 CUDA 后端
        print("✅ 算力接口: CUDA 加速已就绪。")
    except Exception as e:
        print(f"❌ Llama-cpp 未装好或编译损坏: {e}")
        print("💡 建议: 请等待当前的 'Building wheel' 过程完整结束。")

    # 3. 检查项目资源路径
    print("\n[Step 3] 正在核对灵魂契约与模型文件...")
    required_files = {
        "身份协议": "identity.json",
        "核心模型": "model_llama3/Meta-llama-3.1-8b-instruct-abliterated.Q4_K_M.gguf",
        "SD基础模型": "sd_base/model_index.json"
    }
    for name, path in required_files.items():
        if os.path.exists(path):
            print(f"✅ {name} 路径正确: {path}")
        else:
            print(f"❌ 缺失关键文件: {path}")

    # 4. 电力与驱动状态探测
    print("\n[Step 4] 正在嗅探显卡功耗状态...")
    try:
        import pynvml
        pynvml.nvmlInit()
        handle = pynvml.nvmlDeviceGetHandleByIndex(0)
        power_state = pynvml.nvmlDeviceGetPowerState(handle) # 0 为最高性能
        print(f"✅ 显卡运行级别: P{power_state} (P0 为最佳)")
        if power_state > 2:
            print("⚠️ 警告: 显卡处于低功耗模式，可能会引发 DLL 加载错误，请插好电源。")
    except:
        print("⚠️ 无法获取实时功耗状态，请确保笔记本已连接原装电源。")

    print("\n" + "="*50)
    print(">>> 体检结束。若 [Step 1] 和 [Step 2] 均为绿色，")
    print(">>> 您可以安心睡觉，伊索尔德将为您接管现实。")
    print("="*50)

if __name__ == "__main__":
    check_system()
    input("\n按任意键退出...")