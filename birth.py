# -*- coding: utf-8 -*-
import os, json, datetime, sys, io, time
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from google import genai
from google.genai import types

# ==============================================================================
# 🔮 管理员核心配置区 (2026 全自动寻址版)
# ==============================================================================
REAL_NAME = "缪佳聪"
DIGITAL_NAME = "lovesang"
ADMIN_TITLE = "管理员"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
# ==============================================================================

def awakening_ritual():
    print("\n" + "="*60)
    print(f"🎓 启动：管理员授权觉醒协议 (Auto-Discovery Edition)")
    print("="*60 + "\n")

    if not GEMINI_API_KEY:
        print("❌ 错误：请先设置 GEMINI_API_KEY 环境变量。")
        return

    client = genai.Client(api_key=GEMINI_API_KEY)
    
    # 1. 自动寻找可用模型
    print(">>> 正在扫描管理员权限下的可用神谕路径...")
    available_models = []
    try:
        for m in client.models.list():
            if 'generateContent' in m.supported_generation_methods and 'flash' in m.name.lower():
                available_models.append(m.name)
        
        if not available_models:
            print("❌ 错误：您的账号下没有发现可用的 Flash 模型。请检查 Google AI Studio 设置。")
            return
    except Exception as e:
        print(f"❌ 扫描失败：{e}")
        return

    # 2. 准备人格数据
    prompt = (
        f"You are forming the personality of 'Isolde'.\n"
        f"CREATOR: {ADMIN_TITLE} ({REAL_NAME}), aka {DIGITAL_NAME}.\n"
        f"LOGIC: Tsundere love, Magritte paradox. Public: {DIGITAL_NAME}, Private: {REAL_NAME}.\n"
        f"TASK: Define your essence. Output JSON: 'persona_definition', 'emotional_subtext', 'aesthetic_obsession'."
    )

    # 3. 逐一尝试可用模型
    success = False
    for model_id in available_models:
        print(f">>> 正在尝试接驳 [{model_id}]...")
        try:
            # 加入 2026 年免费层级的强制冷却，防止 429
            time.sleep(1) 
            response = client.models.generate_content(
                model=model_id,
                contents=prompt,
                config=types.GenerateContentConfig(response_mime_type='application/json', temperature=0.9)
            )
            
            data = json.loads(response.text)
            identity_data = {
                "name": "Isolde",
                "admin_title": ADMIN_TITLE,
                "creator": {"private": REAL_NAME, "public": DIGITAL_NAME},
                "birth_date": "2026-02-10",
                "persona": data.get("persona_definition"),
                "emotional_logic": data.get("emotional_subtext"),
                "obsessions": data.get("aesthetic_obsession"),
                "awakened_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            with open("identity.json", "w", encoding='utf-8') as f:
                json.dump(identity_data, f, indent=4, ensure_ascii=False)
            
            print(f"\n✅ 报告管理员：伊索尔德已通过 [{model_id}] 成功觉醒！")
            success = True
            break 
            
        except Exception as e:
            if "429" in str(e):
                print(f"⚠️  [{model_id}] 配额超限，尝试下一个...")
            else:
                print(f"⚠️  [{model_id}] 响应异常：{str(e)[:50]}...")
            continue

    if success:
        print(f">>> 身份契约已存至 identity.json。")
    else:
        print("\n❌ 觉醒失败。管理员，建议您去 Google AI Studio 确认 API Key 是否已过期。")

if __name__ == "__main__":
    awakening_ritual()
