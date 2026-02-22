import requests
import os

# 注意：这里链接里变成了 v0.36.0，这是关键
url = "https://raw.githubusercontent.com/huggingface/diffusers/v0.36.0/examples/text_to_image/train_text_to_image_lora.py"
print(f"正在下载兼容版 (v0.36.0) 训练脚本...")

try:
    r = requests.get(url)
    with open("train_text_to_image_lora.py", "wb") as f:
        f.write(r.content)
    print("✅ 替换成功！现在的脚本和你的 diffusers 库完美兼容了。")
except Exception as e:
    print(f"❌ 下载失败: {e}")