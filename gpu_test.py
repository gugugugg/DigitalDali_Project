import sys
import os
import ctypes

def check_environment():
    print("=" * 60)
    print("🔍 [RTX 5060 唤醒诊断程序]")
    print("=" * 60)
    
    # 1. 获取准确的 Python 路径
    python_path = sys.executable
    print(f"👉 您必须添加到图形设置的路径是：\n   {python_path}")
    print("-" * 60)
    
    # 2. 检查 DLL 路径
    print("正在检查依赖库...")
    try:
        # 尝试预加载 OpenMP
        ctypes.CDLL('libiomp5md.dll')
        print("✅ OpenMP 库 (libiomp5md.dll) 加载正常")
    except Exception as e:
        print(f"❌ OpenMP 库加载失败: {e}")
        print("   -> 请运行: pip install intel-openmp")

    # 3. 尝试导入 torch
    print("\n正在尝试唤醒 PyTorch (cu128)...")
    try:
        # 强行注入
        import torch
        print(f"✅ 成功唤醒！PyTorch 版本: {torch.__version__}")
        print(f"✅ CUDA 状态: {torch.version.cuda}")
        if torch.cuda.is_available():
            print(f"✅ 显卡已接管: {torch.cuda.get_device_name(0)}")
            print("🎉 恭喜！WinError 1114 已解除，您可以运行 app_gui.py 了！")
        else:
            print("⚠️ 警告: PyTorch 加载了，但没找到显卡 (可能是驱动问题)")
    except OSError as e:
        if "WinError 1114" in str(e):
            print("\n❌ 唤醒失败！Windows 依然在拦截显卡调用。")
            print("请再次确认：")
            print("1. 这一行路径是否已加入图形设置并选了【高性能】？")
            print(f"   -> {python_path}")
            print("2. 您是否重启了电脑？(必须重启)")
            print("3. 显卡驱动是否已更新到 R570+？")
        else:
            print(f"❌ 其他错误: {e}")
    except Exception as e:
        print(f"❌ 未知错误: {e}")
    
    input("\n按回车键退出...")

if __name__ == "__main__":
    check_environment()