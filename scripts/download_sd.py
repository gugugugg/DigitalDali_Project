import os
os.environ["HF_ENDPOINT"] = "https://hf-mirror.com"
from huggingface_hub import snapshot_download

print(">>> [视觉底模强化下载] 正在尝试恢复进度...")
# 减少并发数，避免带宽过载导致超时
max_retries = 5

for i in range(max_retries):
    try:
        snapshot_download(
            repo_id="runwayml/stable-diffusion-v1-5",
            local_dir="sd_base",
            local_dir_use_symlinks=False,
            resume_download=True,
            max_workers=2,  # 降低并发数，虽然慢一点但更稳，不容易断开
            etag_timeout=60 # 延长超时等待时间
        )
        print("✅ 视觉底模下载圆满完成！")
        break
    except Exception as e:
        print(f"⚠️ 第 {i+1} 次尝试由于网络波动中断，正在准备自动重试...")
        if i == max_retries - 1:
            print("❌ 多次重试失败，请检查网络或稍后再试。")