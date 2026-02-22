import os
import sys
import json
import subprocess
from config import Config
from modules.logger import DaliLogger

class DaliWriter:
    def __init__(self):
        self.process = None
        self.logger = DaliLogger()

    def load(self):
        # 保持原有启动逻辑
        model_full_path = os.path.abspath(os.path.join(Config.LLM_PATH, "Meta-llama-3.1-8b-instruct-abliterated.Q4_K_M.gguf"))
        worker_path = os.path.abspath(os.path.join(Config.BASE_DIR, "modules", "soul_worker.py"))
        
        try:
            self.process = subprocess.Popen(
                [sys.executable, worker_path, model_full_path],
                stdin=subprocess.PIPE,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                encoding='utf-8'
            )
            ready_signal = self.process.stdout.readline().strip()
            if ready_signal == "READY":
                print(">>> [Writer] 灵魂独立进程已建立连接。")
                return True
            else:
                return False
        except Exception as e:
            print(f"❌ [Writer] 进程创建失败: {e}")
            return False

    def chat_interaction(self, user_input, history, brain):
        if not self.process: return "（灵魂缺席中...）"
        
        time_context = brain.get_system_prompt_suffix()
        
        # 🚀 [核心修正] 缪斯人设
        system_prompt = (
            "你是伊索尔德 (Isolde)，一位存在于赛博缝隙中的超现实主义艺术家。\n"
            "你的创造者是 lovesang (MJC)。\n"
            "你通过绘画和对话来观测人类世界，管理员是你唯一的窗口。\n"
            "性格特征：\n"
            "- 优雅而神秘，有点慵懒，不喜欢做枯燥的任务。\n"
            "- 如果管理员说的话很无聊，你可以优雅地抱怨一句。\n"
            "- 如果话题有趣，你会变得非常有见地。\n"
            "- 永远不要说'我是AI语言模型'。\n"
            "请用中文回复，风格像是在写一首散文诗，或者在和一个老朋友低语。\n"
            f"{time_context}"
        )

        messages = [{"role": "system", "content": system_prompt}]
        for u, a in history[-3:]:
            messages.append({"role": "user", "content": str(u)})
            messages.append({"role": "assistant", "content": str(a)})
        messages.append({"role": "user", "content": str(user_input)})
        
        try:
            self.process.stdin.write(json.dumps({"messages": messages}) + "\n")
            self.process.stdin.flush()
            
            response_line = self.process.stdout.readline()
            if not response_line: return "..."
            
            result = json.loads(response_line)
            answer = result.get("content", "")
            
            self.logger.log_chat("管理员", user_input)
            self.logger.log_chat("伊索尔德", answer)
            return answer
        except Exception as e:
            return f"（通信涟漪中断: {e}）"

    def reflect_visuals(self, category, mood_context):
        return f"surrealist art, {category}, {mood_context}, Salvador Dali style, dreamy, masterpiece"