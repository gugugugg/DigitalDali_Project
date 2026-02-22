import os
import time

# 1. 强制设置国内镜像 (这是关键！)
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"

from huggingface_hub import snapshot_download

def download_model():
    print(">>> [开始下载] 正在连接 hf-mirror.com 镜像站...")
    print(">>> 目标模型: Qwen/Qwen2.5-1.5B-Instruct")
    print(">>> 保存位置: ./model_qwen")
    
    start_time = time.time()
    
    try:
        # 使用 snapshot_download 直接下载整个模型文件夹
        snapshot_download(
            repo_id="Qwen/Qwen2.5-1.5B-Instruct",
            local_dir="model_qwen",           # 下载到当前目录下的 model_qwen 文件夹
            local_dir_use_symlinks=False,     # 关键：不使用符号链接，直接下载实文件
            resume_download=True,             # 支持断点续传
            max_workers=8                     # 开启多线程加速
        )
        print(f"\n✅ 下载成功！耗时: {time.time() - start_time:.2f} 秒")
        print(">>> 现在你可以继续重构代码了！")
        
    except Exception as e:
        print(f"\n❌ 下载失败: {e}")
        print(">>> 请检查网络连接，或尝试重新运行此脚本。")

if __name__ == "__main__":
    download_model()