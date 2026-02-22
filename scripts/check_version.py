import importlib.metadata
import sys

# === 核心依赖列表 ===
PACKAGES = [
    "gradio",          # UI 界面 (必须 >= 4.0 才有 show_copy_button)
    "diffusers",       # AI 绘画
    "transformers",    # 语言模型
    "torch",           # 深度学习底层
    "google-genai",    # Google API 连接库
    "accelerate"       # 显存优化
]

def check_versions():
    print("="*40)
    print(f"🔍 Digital Isolde OS - 环境体检报告")
    print(f"🐍 Python 版本: {sys.version.split()[0]}")
    print("="*40)

    for pkg in PACKAGES:
        try:
            version = importlib.metadata.version(pkg)
            status = "✅ 正常"
            
            # 特别检查 Gradio 版本
            if pkg == "gradio":
                major_ver = int(version.split('.')[0])
                if major_ver < 4:
                    status = "❌ 过低 (需升级到 4.0+)"
                else:
                    status = "✅ 完美 (支持新特性)"
            
            print(f"{pkg.ljust(15)} : {version.ljust(10)} | {status}")
            
        except importlib.metadata.PackageNotFoundError:
            print(f"{pkg.ljust(15)} : ⚠️ 未安装")

    print("="*40)
    print("💡 如果 Gradio 显示“过低”，请运行升级命令。")

if __name__ == "__main__":
    check_versions()