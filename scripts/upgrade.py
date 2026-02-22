import subprocess
import sys
import os
import time

# ============================================================
# 🔧 配置区：核心依赖列表
# ============================================================
# 这些是 Digital Isolde OS 运行所需的关键组件
TARGET_PACKAGES = [
    "gradio",          # UI 框架 (目标：4.0+)
    "diffusers",       # AI 绘画核心
    "transformers",    # 语言模型核心
    "accelerate",      # 显存优化
    "google-genai"     # 神谕连接库
]

# ⚡ 国内加速镜像 (清华源)，解决下载慢/超时问题
MIRROR_URL = "https://pypi.tuna.tsinghua.edu.cn/simple"

def log(msg):
    print(f">>> [Upgrade] {msg}")

def get_installed_version(package_name):
    """获取当前安装的版本"""
    try:
        from importlib.metadata import version
        return version(package_name)
    except:
        return "未安装 (Not Found)"

def run_upgrade():
    print("="*60)
    print("🚀 启动：伊索尔德运行环境进化程序")
    print("="*60 + "\n")

    # 1. 临时清除代理环境变量，防止 pip 报错 (SSL Error)
    # 很多时候 pip 挂代理反而会失败，使用国内源直连最稳
    os.environ.pop("HTTP_PROXY", None)
    os.environ.pop("HTTPS_PROXY", None)
    
    python_exe = sys.executable
    success_count = 0

    for pkg in TARGET_PACKAGES:
        current_v = get_installed_version(pkg)
        log(f"正在检查 {pkg} (当前: {current_v})...")
        
        try:
            # 构造 pip 升级命令
            # --upgrade: 强制升级
            # -i: 指定镜像源
            cmd = [
                python_exe, "-m", "pip", "install", 
                "--upgrade", pkg, 
                "-i", MIRROR_URL
            ]
            
            log(f"开始下载并编译 {pkg}，请耐心等待...")
            subprocess.check_call(cmd)
            
            new_v = get_installed_version(pkg)
            log(f"✅ {pkg} 升级成功！({current_v} -> {new_v})\n")
            success_count += 1
            
        except subprocess.CalledProcessError:
            log(f"❌ {pkg} 升级失败。请检查网络连接。\n")
        except Exception as e:
            log(f"❌ 发生意外错误: {e}\n")

    print("="*60)
    if success_count == len(TARGET_PACKAGES):
        print("🎉 进化完成！所有核心组件已达最新状态。")
        print("💡 建议：现在您可以使用 Digital Isolde v3.0 (旗舰版) 代码了。")
    else:
        print(f"⚠️ 部分组件升级失败 ({success_count}/{len(TARGET_PACKAGES)})。建议重新运行此脚本。")
    print("="*60)
    
    # 倒计时退出
    for i in range(5, 0, -1):
        print(f"\r程序将在 {i} 秒后退出...", end="")
        time.sleep(1)

if __name__ == "__main__":
    run_upgrade()