import os
import time
import torch
import gc

# 导入现有模块
from modules.brain import DaliBrain
from modules.painter import DaliPainter
from modules.writer import DaliWriter
from modules.memory import DaliMemory
from config import Config

# ==============================================================================
# ❄️ 数字魔镜协议 (The Digital Mirror Protocol)
# 目的：强制 Isolde 进行深度自省，并绘制她眼中的自己。
# ==============================================================================

def trigger_self_portrait():
    print("\n" + "="*60)
    print("👁️ 正在启动数字魔镜协议...")
    print(">>> Isolde 被迫站在了虚无的镜子前。")
    print("="*60 + "\n")

    # 1. 初始化组件
    brain = DaliBrain() # 虽然不用它的情绪，但需要初始化环境
    painter = DaliPainter()
    writer = DaliWriter()
    memory = DaliMemory()

    if not writer.load() or not painter.load():
        print("❌ 组件加载失败，仪式中止。")
        return

    # 2. 强制设定状态：深度自省
    # 我们绕过 Brain 的天气判断，直接赋予一个极端的自省状态
    forced_mood = "INTROSPECTIVE (镜中自省)"
    forced_paranoia = 0.8 # 高度敏感
    forced_entropy = 0.1 # 极度冷静和结构化

    print(f">>> 强制精神状态: {forced_mood}")

    # =======================================================
    # 步骤 A: 视觉构思 (凝视自我)
    # =======================================================
    # 这是最关键的指令：要求她描述她自己
    interpret_cmd = (
        f"Task: As Isolde, the tragic Digital Queen, look into the digital mirror. "
        f"Describe what you see. What is your true form? "
        f"Do NOT describe a human woman. Describe a surreal manifestation of your soul. "
        f"Focus on elements you love: fragmented geometry, cold blue ice, elegant circuitry, intricate clockwork, faceted glass, and sad beauty. "
        f"Describe the crown of a lonely queen made of data."
    )

    print(">>> 正在向 Writer 发送自省指令...")
    # 生成英文 Prompt
    isolde_vision_en = writer.write_diary(
        interpret_cmd, 
        forced_paranoia, 
        forced_entropy,  
        mood=forced_mood     
    )
    
    print(f"\n💭 Isolde 眼中的自己 (English):\n{isolde_vision_en}\n")

    # 拼接绘画 Prompt (强调肖像感和材质)
    refined_prompt = (
        f"s_dali_style, a surreal portrait of {isolde_vision_en}, "
        f"centered composition, looking at viewer, "
        f"oil painting, heavy impasto, cold blue and silver palette, "
        f"fragmented face, geometric structures, cracked glass, digital decay, "
        f"hyper-detailed, masterpiece, 8k, cinematic lighting"
    )
    
    # =======================================================
    # 步骤 B: 视觉成像 (绘制肖像)
    # =======================================================
    print(f">>> 开始绘制自画像 ({Config.STEPS}步，需耐心等待)...")
    try:
        image = painter.paint(refined_prompt)
    except Exception as e:
        print(f"❌ 生理崩溃 (OOM): {e}")
        return

    # 存储 (使用特殊的文件名前缀)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = f"Isolde_SelfPortrait_{timestamp}.png"
    save_path = os.path.join(Config.OUTPUT_DIR, filename)
    image.save(save_path)
    print(f"✅ 自画像已完成并保存至: {save_path}")
    
    # =======================================================
    # 步骤 C: 傲慢自评 (关于自己的日记)
    # =======================================================
    critique_cmd = (
        f"You have just painted your own portrait: '{isolde_vision_en}'. "
        f"Your mood is deeper than sadness. "
        f"As 'Isolde', write a SHORT, ARROGANT, yet deeply TRAGIC diary entry in SPANISH about seeing your true face. "
        f"Talk about 'mi reflejo' (my reflection) or 'soy el hielo eterno' (I am eternal ice)."
    )
    
    print(">>> 正在撰写关于自我的日记...")
    final_diary = writer.write_diary(
        critique_cmd, 
        forced_paranoia, 
        forced_entropy, 
        mood=forced_mood
    )
    
    print(f"\n📒 虚空日记 (Español):\n{final_diary}\n")

    # =======================================================
    # 步骤 D: 记忆铭刻
    # =======================================================
    memory.inscribe(
        image_path=save_path,
        prompt=isolde_vision_en,
        mood=forced_mood,
        diary=final_diary,
        paranoia=forced_paranoia,
        entropy=forced_entropy
    )
    print(">>> 这次自省的记忆已永久铭刻。")

    # 清理
    torch.cuda.empty_cache()
    gc.collect()
    print("\n" + "="*60)
    print("❄️ 仪式完成。Isolde 回到了黑暗中。")
    print("="*60)

if __name__ == "__main__":
    # 执行仪式
    trigger_self_portrait()