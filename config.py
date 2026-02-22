import os

class Config:
    # --- 基础路径配置 ---
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    OUTPUT_DIR = os.path.join(BASE_DIR, "gallery") 
    LLM_PATH = os.path.join(BASE_DIR, "model_llama3") 
    SD_PATH = os.path.join(BASE_DIR, "sd_base") 
    
    # --- 🚀 [5060 架构优化] 视觉生成参数 ---
    STEPS = 20         # 针对 JIT 编译优化的步数
    GUIDANCE = 7.5     
    IMG_SIZE = 512     # 8GB 显存的安全线
    
    # --- 🎭 灵魂特质：自律进化参数 ---
    # 当管理员闲置超过此秒数，伊索尔德将开始感到审美饥渴
    IDLE_EVOLVE_SECONDS = 300 
    
    # --- 系统与窗口设置 ---
    WINDOW_TITLE = "Digital Isolde OS - Huanggang Base"
    WINDOW_SIZE = (1300, 900)
    
    # --- 艺术过滤器：反“平庸现实”协议 ---
    NEGATIVE_PROMPT = (
        "low quality, blurry, grainy, text, watermark, realistic photo, "
        "photography, 3d render, anime, messy lines, dull colors"
    )

if not os.path.exists(Config.OUTPUT_DIR):
    os.makedirs(Config.OUTPUT_DIR)