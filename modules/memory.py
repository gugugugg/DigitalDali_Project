import os
import json
import random
import time
from config import Config

class DaliMemory:
    def __init__(self):
        # 记忆数据库文件
        self.memory_file = os.path.join(Config.BASE_DIR, "dali_memory.json")
        self.short_term_buffer = [] # 短期记忆 (RAM)
        self._load_memory()

    def _load_memory(self):
        """从硬盘加载前世记忆"""
        if os.path.exists(self.memory_file):
            try:
                with open(self.memory_file, 'r', encoding='utf-8') as f:
                    self.long_term_history = json.load(f)
                print(f">>> [Memory] 已唤醒 {len(self.long_term_history)} 段前世记忆。")
            except:
                self.long_term_history = []
                print(">>> [Memory] 记忆受损，意识重置。")
        else:
            self.long_term_history = []
            print(">>> [Memory] 初次诞生，记忆库为空。")

    def inscribe(self, image_path, prompt, mood, diary, paranoia, entropy):
        """铭刻当前时刻 (存入数据库)"""
        record = {
            "timestamp": time.time(),
            "date_str": time.strftime("%Y-%m-%d %H:%M:%S"),
            "image_path": image_path,
            "prompt": prompt,
            "mood": mood,             # 当时的生理痛感
            "diary": diary,           # 当时的傲慢日记
            "state": {"p": paranoia, "e": entropy}
        }
        
        # 存入列表
        self.long_term_history.append(record)
        
        # 立即持久化 (防止突然断电导致的失忆)
        try:
            with open(self.memory_file, 'w', encoding='utf-8') as f:
                json.dump(self.long_term_history, f, ensure_ascii=False, indent=2)
            print(f">>> [Memory] 记忆已铭刻: {mood} 状态下的杰作。")
        except Exception as e:
            print(f"❌ [Memory] 铭刻失败: {e}")

    def archaeology(self):
        """
        考古逻辑：重启时调用
        随机回溯一段过去的记忆，作为今生的性格底色
        """
        if not self.long_term_history:
            return None
        
        # 随机抽取一段记忆 (未来可升级为向量检索)
        past_life = random.choice(self.long_term_history)
        
        print(f">>> [Memory] 正在回溯前世... {past_life['date_str']}")
        return {
            "text": f"回溯到 {past_life['date_str']}，那时我处于 {past_life['mood']} 状态，画下了 '{past_life['prompt'][:30]}...'",
            "mood_echo": past_life['mood'], # 前世的情绪回响
            "image": past_life['image_path']
        }