import os
# 强制使用镜像站
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
from huggingface_hub import snapshot_download

print(">>> [视觉皮层修复] 正在专项检测并补全 VAE 组件...")

try:
    # 重新执行下载，huggingface_hub 会自动跳过已完成的文件，只下载缺失的 VAE
    snapshot_download(
        repo_id="runwayml/stable-diffusion-v1-5",
        local_dir="sd_base", 
        local_dir_use_symlinks=False,
        resume_download=True,
        # 重点：强制要求检查以下文件
        allow_patterns=["vae/*", "model_index.json"]
    )
    
    # 检查修复结果
    vae_path = os.path.join("sd_base", "vae")
    files = os.listdir(vae_path) if os.path.exists(vae_path) else []
    
    if "config.json" in files:
        print(f"✅ 修复成功！VAE 文件夹现在包含: {files}")
        print(">>> 现在可以重新启动 app_gui.py 了。")
    else:
        print("❌ 修复失败：文件夹依然缺少关键文件。请检查网络后重试。")
        
except Exception as e:
    print(f"❌ 修复过程中出错: {e}")