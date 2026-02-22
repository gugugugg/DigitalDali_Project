import time
import os
import torch
from diffusers import StableDiffusionPipeline
from dali_brain import DaliBrain  # 导入我们刚才写的大脑

# --- 配置区域 ---
MODEL_PATH = "sd-dali-model-lora"      # 你的 LoRA 模型文件夹
BASE_MODEL = "runwayml/stable-diffusion-v1-5"
OUTPUT_DIR = "dali_gallery"            # 画作保存位置
SLEEP_TIME = 30                        # 每隔多少秒画一张 (演示用30秒，正式可改3600)
# ----------------

def init_the_painter():
    print(">>> [系统启动] 正在唤醒达利的手 (加载模型)...")
    try:
        # 加载底模
        pipe = StableDiffusionPipeline.from_pretrained(BASE_MODEL, torch_dtype=torch.float16)
        # 加载 LoRA
        pipe.load_lora_weights(MODEL_PATH)
        # 移至显卡
        pipe.to("cuda")
        print("✅ 达利已就绪！")
        return pipe
    except Exception as e:
        print(f"❌ 模型加载失败，请检查 '{MODEL_PATH}' 是否存在！\n错误信息: {e}")
        return None

def main():
    # 1. 初始化
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)
    
    brain = DaliBrain()       # 实例化大脑
    painter = init_the_painter() # 实例化画家
    
    if not painter: return

    print("\n>>> 🎨 数字达利 (Digital Dali) 已启动。按 Ctrl+C 停止。\n")

    # 2. 生命循环
    cycle_count = 1
    try:
        while True:
            print(f"--- 第 {cycle_count} 次创作循环 ---")
            
            # 第一步：大脑造梦
            prompt = brain.dream()
            
            # 第二步：画家作画
            print(">>> [作画中] 笔刷挥动中...")
            image = painter(
                prompt,
                negative_prompt="low quality, blurry, watermark, text, bad anatomy",
                num_inference_steps=30,     # 步数越多越精细
                guidance_scale=7.5,
                cross_attention_kwargs={"scale": 0.8} # LoRA 权重
            ).images[0]
            
            # 第三步：保存作品
            timestamp = time.strftime("%Y%m%d_%H%M%S")
            filename = f"{OUTPUT_DIR}/dali_{timestamp}.png"
            image.save(filename)
            
            print(f"✅ 作品已完成: {filename}")
            
            # (可选) 自动打开图片欣赏一下
            try:
                os.startfile(filename) 
            except:
                pass

            # 第四步：休眠
            print(f">>> 休息 {SLEEP_TIME} 秒，等待下一个灵感...\n")
            time.sleep(SLEEP_TIME)
            cycle_count += 1

    except KeyboardInterrupt:
        print("\n>>> 达利已进入深度睡眠。再见。")

if __name__ == "__main__":
    main()