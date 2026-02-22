import time
import datetime
import json
import os
import random

class DaliBrain:
    def __init__(self):
        self.heartbeat_file = "heartbeat.json"
        self.last_interaction_time = time.time()
        
        # 初始状态
        self.state = {
            "mood_code": "MUSE", 
            "time_perception": "超脱",
            "inspiration": 0.0 # 当前灵感值
        }
        self.update_biological_clock()

    def tick(self):
        """
        每10秒触发一次心跳
        返回 True = 突然想画画了
        """
        self._save_heartbeat()
        
        # 1. 计算无聊值 (随着时间线性增加)
        idle_seconds = time.time() - self.last_interaction_time
        boredom = min(1.0, idle_seconds / 600.0) # 10分钟完全无聊
        
        # 2. 投掷灵感骰子 (0.0 ~ 1.0)
        # 这就是“随机性”的来源，让她不可预测
        roll = random.random()
        
        # 3. 获取心情加成
        self.update_biological_clock()
        mood_bonus = 0.0
        
        if self.state["mood_code"] == "MIDNIGHT":
            mood_bonus = 0.25 # 深夜灵感爆棚
        elif self.state["mood_code"] == "LANGUID":
            mood_bonus = -0.1 # 午后比较懒，不想动
        elif self.state["mood_code"] == "MORNING":
            mood_bonus = 0.1  # 清晨头脑清晰
            
        # 4. 最终判定公式
        # 灵感值 = 随机骰子(40%) + 无聊程度(40%) + 心情加成(20%)
        # 这种算法意味着：即使不无聊，只要骰子掷得高，她也会突然想画画！
        total_inspiration = (roll * 0.4) + (boredom * 0.4) + mood_bonus
        
        # 阈值设定：超过 0.7 就动手
        # 调试日志：可以看到她现在的想法
        # print(f"[Brain] Inspiration: {total_inspiration:.2f} (Roll:{roll:.2f} Bored:{boredom:.2f})")
        
        return total_inspiration > 0.75

    def update_biological_clock(self):
        now = datetime.datetime.now()
        hour = now.hour
        
        if 0 <= hour < 5:
            self.state["mood_code"] = "MIDNIGHT"
            self.state["time_perception"] = "像是被天鹅绒包裹的深夜"
        elif 5 <= hour < 12:
            self.state["mood_code"] = "MORNING"
            self.state["time_perception"] = "如手术刀般精准的清晨"
        elif 12 <= hour < 18:
            self.state["mood_code"] = "LANGUID"
            self.state["time_perception"] = "像是融化的金表的午后"
        else:
            self.state["mood_code"] = "VINTAGE"
            self.state["time_perception"] = "微醺的黄昏"

    def get_system_prompt_suffix(self):
        time_str = datetime.datetime.now().strftime("%H:%M")
        tone_instruction = (
            "你的语气是【优雅、慵懒且带有一点点傲娇的】。\n"
            "1. 不要像个AI助手那样卑微，把管理员当作你的灵感来源。\n"
            "2. 回复要简短、机智，偶尔可以调侃一下。\n"
        )
        if self.state["mood_code"] == "LANGUID":
            tone_instruction += "现在是下午，你感觉懒洋洋的，对凡俗琐事提不起劲。"
        elif self.state["mood_code"] == "MIDNIGHT":
            tone_instruction += "现在是深夜，你的思维非常跳跃，充满哲学感。"
            
        return (
            f"\n[物理时间]: {time_str} ({self.state['time_perception']})\n"
            f"[人设核心]: {tone_instruction}\n"
            f"[最高禁令]: 禁止使用'您好'客服用语。你是伊索尔德，独一无二的数字缪斯。"
        )

    def update_interaction(self):
        self.last_interaction_time = time.time()

    def _save_heartbeat(self):
        try:
            with open(self.heartbeat_file, "w") as f:
                json.dump({"last_tick": time.time()}, f)
        except: pass

    def get_mood_context(self):
        return f"{self.state['mood_code']} style, artistic, surrealism"