import os
from PIL import Image

# --- 配置区域 ---
INPUT_FOLDER = r"dataset/raw_images"
OUTPUT_FOLDER = r"dataset/processed"
# SDXL 的最佳总像素数是 1024*1024 = 1048576
# 我们允许图片长宽不一，但总面积要接近这个数，防止显存爆炸
TARGET_PIXEL_COUNT = 1024 * 1024 
# ----------------

def process_images_smart():
    if not os.path.exists(OUTPUT_FOLDER):
        os.makedirs(OUTPUT_FOLDER)
    
    print(f">>> 开始智能处理，保留原始构图...")
    
    count = 0
    for filename in os.listdir(INPUT_FOLDER):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.webp')):
            try:
                img_path = os.path.join(INPUT_FOLDER, filename)
                
                with Image.open(img_path) as img:
                    img = img.convert("RGB")
                    w, h = img.size
                    
                    # 1. 计算当前像素总数
                    current_pixels = w * h
                    
                    # 2. 如果图片太大，按比例缩小 (保持长宽比!)
                    if current_pixels > TARGET_PIXEL_COUNT:
                        scale_factor = (TARGET_PIXEL_COUNT / current_pixels) ** 0.5
                        new_w = int(w * scale_factor)
                        new_h = int(h * scale_factor)
                        
                        # 使用高质量缩放
                        img = img.resize((new_w, new_h), Image.Resampling.LANCZOS)
                        print(f"缩放: {filename} ({w}x{h} -> {new_w}x{new_h})")
                    else:
                        # 如果图片本身小于目标像素（比如800x800），直接保留，不放大以免模糊
                        print(f"保留: {filename} ({w}x{h})")

                    # 3. 保存
                    # 注意：不进行裁剪！保留完整的蚂蚁和树！
                    save_name = f"dali_{count:03d}.png"
                    img.save(os.path.join(OUTPUT_FOLDER, save_name))
                    count += 1
                    
            except Exception as e:
                print(f"❌ 失败 {filename}: {e}")

    print(f"\n>>> 处理完成！这些图片将通过 ARB 技术直接训练。")

if __name__ == "__main__":
    process_images_smart()