import os
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

# --- 配置区域 ---
IMAGE_FOLDER = r"dataset/processed"
TRIGGER_WORD = "s_dali_style"
# ----------------

def auto_caption():
    print(f">>> 正在加载 BLIP 模型 (强制使用 CPU 模式)...")
    
    # 强制指定使用 CPU，避开 RTX 5060 的兼容性问题
    device = "cpu"
    
    try:
        # 加载处理器和模型
        processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
        model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base").to(device)
    except Exception as e:
        print(f"❌ 模型加载失败: {e}")
        return

    print(f">>> 模型就绪！开始为达利的画作撰写描述...")

    files = [f for f in os.listdir(IMAGE_FOLDER) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
    
    if not files:
        print("❌ 文件夹里没有图片！请检查路径。")
        return

    count = 0
    for idx, filename in enumerate(files):
        img_path = os.path.join(IMAGE_FOLDER, filename)
        txt_path = os.path.join(IMAGE_FOLDER, os.path.splitext(filename)[0] + ".txt")
        
        # 如果 txt 已经存在且不为空，跳过（断点续传）
        if os.path.exists(txt_path) and os.path.getsize(txt_path) > 0:
            print(f"[{idx+1}/{len(files)}] ⚠️ 跳过 (已存在): {filename}")
            continue

        try:
            image = Image.open(img_path).convert('RGB')
            
            # 使用 CPU 进行推理
            inputs = processor(image, return_tensors="pt").to(device)
            
            # 生成描述
            out = model.generate(**inputs, max_new_tokens=50)
            caption = processor.decode(out[0], skip_special_tokens=True)
            
            final_caption = f"{TRIGGER_WORD}, {caption}"
            
            with open(txt_path, "w", encoding="utf-8") as f:
                f.write(final_caption)
                
            print(f"[{idx+1}/{len(files)}] ✅ 完成: {filename}")
            print(f"    -> {final_caption}")
            count += 1
            
        except Exception as e:
            print(f"❌ 处理失败 {filename}: {e}")

    print(f"\n>>> 全部完成！共处理了 {count} 张图片。")
    print(f">>> 你的数据准备工作已全部结束！")

if __name__ == "__main__":
    auto_caption()