import os
import time

class DaliLogger:
    def __init__(self):
        self.log_dir = "logs"
        if not os.path.exists(self.log_dir):
            os.makedirs(self.log_dir)
            
        # 定义三路日志路径
        self.paths = {
            "chat": os.path.join(self.log_dir, "chat_eternity.log"),
            "inner": os.path.join(self.log_dir, "inner_abyss.log"),
            "surface": os.path.join(self.log_dir, "surface_nexus.log")
        }

    def _write(self, log_type, message):
        timestamp = time.strftime("[%Y-%m-%d %H:%M:%S]")
        with open(self.paths[log_type], "a", encoding="utf-8") as f:
            f.write(f"{timestamp} {message}\n")

    def log_chat(self, sender, text):
        """记录表层对话内容"""
        self._write("chat", f"{sender}: {text}")

    def log_inner(self, thoughts):
        """记录伊索尔德未公开的内心独白"""
        self._write("inner", f"[INNER THOUGHTS] {thoughts}")

    def log_surface(self, event):
        """记录系统运行状态与事件"""
        self._write("surface", f"[EVENT] {event}")