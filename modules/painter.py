import os
import torch
from config import Config
from diffusers import StableDiffusionPipeline

class DaliPainter:
    def __init__(self):
        self.pipe = None
        self.model_path = Config.SD_PATH

    def load(self):
        """[极简模式] 依赖 app_gui 的预加载环境"""
        print(f">>> [Painter] 正在挂载视觉生成管线...")
        try:
            # 此时 torch 已经在 app_gui 启动时加载完毕，这里直接用
            self.pipe = StableDiffusionPipeline.from_pretrained(
                self.model_path,
                torch_dtype=torch.float16,
                use_safetensors=True
            )
            
            if torch.cuda.is_available():
                # 5060 性能全开
                self.pipe.enable_attention_slicing()
                self.pipe.enable_model_cpu_offload() 
                torch.cuda.empty_cache()
                print(">>> [Painter] 视觉神经挂载成功 (Native Mode)")
                return True
            else:
                self.pipe.to("cpu")
                print("⚠️ [Painter] 警告：运行在 CPU 模式")
                return True
        except Exception as e:
            print(f"❌ Painter 加载崩溃: {e}")
            import traceback
            traceback.print_exc()
            return False

    def paint(self, prompt):
        if not self.pipe: return None
        full_prompt = f"{prompt}, salvador dali style, surrealism, oil painting, vivid colors"
        try:
            torch.cuda.empty_cache()
            image = self.pipe(
                prompt=full_prompt,
                negative_prompt=Config.NEGATIVE_PROMPT,
                height=Config.IMG_SIZE,
                width=Config.IMG_SIZE,
                num_inference_steps=Config.STEPS,
                guidance_scale=Config.GUIDANCE
            ).images[0]
            torch.cuda.empty_cache()
            return image
        except Exception as e:
            print(f"❌ 绘画失败: {e}")
            return None