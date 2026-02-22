import os
import sys

# 🚀 显卡通道守护
print(">>> [System] 正在初始化时间与空间内核...")
try:
    import torch
    print(f"✅ 内核加载成功: {torch.__version__} | CUDA: {torch.version.cuda}")
except Exception as e:
    print(f"❌ 内核崩溃: {e}")
    sys.exit(1)

os.environ["CUDA_VISIBLE_DEVICES"] = "0"
os.environ["TORCH_CUDA_ARCH_LIST"] = "12.0" 
os.environ["CUDA_MODULE_LOADING"] = "LAZY"

import time
import threading
import random
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QTextEdit, 
                             QLineEdit, QProgressBar)
from PyQt6.QtGui import QPixmap, QPalette, QBrush, QTextCursor
from PyQt6.QtCore import Qt, pyqtSignal, QObject, QTimer

from modules.brain import DaliBrain
from modules.painter import DaliPainter 
from modules.writer import DaliWriter
from modules.logger import DaliLogger
from config import Config

class UIUpdater(QObject):
    update_log = pyqtSignal(str)
    update_progress = pyqtSignal(int)
    update_skins = pyqtSignal() 
    chat_append = pyqtSignal(str, str)
    chat_image_append = pyqtSignal(str, str)

class IsoldeWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.logger = DaliLogger()
        self.brain = DaliBrain() 
        self.painter = DaliPainter()
        self.writer = DaliWriter()
        self.updater = UIUpdater()
        self.chat_history = []
        self.img_paths = {"bg": os.path.join(Config.BASE_DIR, "background.png")}
        
        self.init_ui()
        self.connect_signals()
        self.setup_autonomous_timer() 

    def init_ui(self):
        self.setWindowTitle(Config.WINDOW_TITLE)
        self.resize(*Config.WINDOW_SIZE)
        self.setStyleSheet("""
            QMainWindow { background-color: #050510; }
            QTextEdit { background: rgba(10, 10, 20, 230); border: none; font-family: "Microsoft YaHei"; font-size: 14px; }
            QPushButton { background: #1a1a40; color: #00d2ff; border-radius: 15px; padding: 10px; font-weight: bold; border: 1px solid #333; }
            QPushButton:hover { background: #2a2a50; }
            QPushButton:disabled { color: #555; border: 1px solid #222; }
            QProgressBar { border: 1px solid #333; border-radius: 5px; text-align: center; color: #00d2ff; background: #050510; }
            QLineEdit { background: #0a0a1a; color: #00d2ff; border: 1px solid #00d2ff; border-radius: 10px; padding: 5px; }
            QLabel { color: #00d2ff; font-family: 'Consolas'; font-weight: bold; }
        """)
        self.main_widget = QWidget(); self.setCentralWidget(self.main_widget)
        self.layout = QVBoxLayout(self.main_widget)
        
        self.status_bar = QLabel(f">>> 系统就绪 | Blackwell Kernel Loaded")
        self.layout.addWidget(self.status_bar)
        
        self.progress_bar = QProgressBar(); self.layout.addWidget(self.progress_bar)
        self.chat_area = QTextEdit(); self.chat_area.setReadOnly(True)
        self.layout.addWidget(self.chat_area)
        
        self.input_field = QLineEdit(); self.input_field.setPlaceholderText("向伊索尔德投递信号...")
        self.input_field.returnPressed.connect(self.process_chat)
        self.layout.addWidget(self.input_field)
        
        btn_group = QHBoxLayout()
        self.btn_wake = QPushButton("🔵 唤醒伊索尔德")
        self.btn_evolve = QPushButton("🎨 强制自律进化")
        self.btn_wake.clicked.connect(self.start_init_thread)
        self.btn_evolve.clicked.connect(self.start_evolution_thread); self.btn_evolve.setEnabled(False)
        btn_group.addWidget(self.btn_wake); btn_group.addWidget(self.btn_evolve)
        self.layout.addLayout(btn_group); self.refresh_theme()

    def connect_signals(self):
        self.updater.update_log.connect(self.status_bar.setText)
        self.updater.update_progress.connect(self.progress_bar.setValue)
        self.updater.update_skins.connect(self.refresh_theme)
        self.updater.chat_append.connect(self.add_chat_entry)
        self.updater.chat_image_append.connect(self.add_image_entry)

    def setup_autonomous_timer(self):
        # 心跳检测：每10秒检查一次大脑是否有灵感
        self.auto_timer = QTimer()
        self.auto_timer.timeout.connect(self.check_autonomous_needs)
        self.auto_timer.start(10000) 

    def check_autonomous_needs(self):
        # 询问大脑：现在想画画吗？(基于随机灵感+无聊值)
        wants_to_paint = self.brain.tick()
        
        # 如果大脑想画，且当前没有在画 (按钮可用)
        if wants_to_paint and self.btn_evolve.isEnabled():
            time_desc = self.brain.state.get('time_perception', '此刻')
            self.updater.update_log.emit(f">>> 伊索尔德：灵感涌现 ({time_desc})，正在捕捉...")
            # 触发自律进化 (被动模式)
            self.start_evolution_thread()

    def start_init_thread(self):
        self.btn_wake.setEnabled(False)
        threading.Thread(target=self.init_process, daemon=True).start()

    def init_process(self):
        try:
            self.updater.update_log.emit(">>> [1/2] 正在唤醒灵魂...")
            if not self.writer.load(): raise Exception("Writer 启动失败")
            self.updater.update_progress.emit(50)
            self.updater.update_log.emit(">>> [2/2] 正在对接视觉内核...")
            if not self.painter.load(): raise Exception("Painter 加载失败")
            self.updater.update_progress.emit(100)
            self.updater.update_log.emit(">>> 伊索尔德：已降临。")
            self.btn_evolve.setEnabled(True); self.updater.update_skins.emit()
            self.updater.chat_append.emit("伊索尔德", "我醒了。管理员，随时准备观测你的梦境。")
        except Exception as e:
            self.updater.update_log.emit(f"❌ 启动崩溃: {e}"); self.btn_wake.setEnabled(True)

    def process_chat(self):
        msg = self.input_field.text()
        if msg:
            self.add_chat_entry("管理员", msg); self.input_field.clear()
            self.brain.update_interaction()
            # 依然保留关键词触发，作为“请求”功能
            need_paint = "画" in msg or "paint" in msg.lower()
            threading.Thread(target=self.chat_task, args=(msg, need_paint), daemon=True).start()

    def chat_task(self, msg, need_paint):
        # 先回复文字
        res = self.writer.chat_interaction(msg, self.chat_history, self.brain)
        self.chat_history.append((msg, res))
        self.updater.chat_append.emit("伊索尔德", res)
        
        # 如果用户请求画画，且当前空闲，则满足他
        if need_paint and self.btn_evolve.isEnabled():
            self.updater.update_log.emit(">>> 伊索尔德：响应绘画请求...")
            time.sleep(1)
            self.evolution_process()

    def start_evolution_thread(self):
        self.btn_evolve.setEnabled(False); threading.Thread(target=self.evolution_process, daemon=True).start()

    def evolution_process(self):
        self.updater.update_log.emit(">>> 正在重构梦境...")
        try:
            mood = self.brain.get_mood_context()
            world_desc = self.writer.reflect_visuals('world', mood)
            
            # 1. 显卡开始工作
            bg_img = self.painter.paint(world_desc)
            if bg_img:
                timestamp = int(time.time())
                save_path = os.path.join(Config.OUTPUT_DIR, f"art_{timestamp}.png")
                bg_img.save(save_path)
                bg_img.save(self.img_paths["bg"])
                
                # 2. 甩出画作
                self.updater.chat_image_append.emit("伊索尔德", save_path)
                self.updater.update_skins.emit()
                
                # 3. 既然是她自己想画的，她得解释一下 (自言自语)
                # 使用特殊的 prompt 让她评价自己的灵感
                comment_prompt = f"你刚刚因为灵感突发（状态：{mood}）创作了这幅画。请用简短、艺术的语言告诉管理员你画了什么，或者你现在的感受。不要说是管理员让你画的。"
                comment = self.writer.chat_interaction(comment_prompt, [], self.brain)
                self.updater.chat_append.emit("伊索尔德", comment)
                
        except Exception as e: self.updater.update_log.emit(f"❌ 异常: {e}")
        finally:
            self.btn_evolve.setEnabled(True)

    def add_chat_entry(self, sender, text):
        """
        Table 布局 - 完美气泡版
        """
        ts = time.strftime("%H:%M")
        
        if "伊索尔德" in sender:
            html = f"""
            <table width="100%" border="0" cellpadding="4" cellspacing="0">
                <tr>
                    <td width="50" valign="top" align="center">
                        <b style="color:#00d2ff; font-size:12px;">ISO</b><br>
                        <span style="color:#666; font-size:10px;">{ts}</span>
                    </td>
                    <td align="left">
                        <div style="background-color:rgba(0, 210, 255, 0.1); border-left: 3px solid #00d2ff; border-radius:5px; padding:8px; color:#e0e0e0;">
                            {text}
                        </div>
                    </td>
                    <td width="30"></td> 
                </tr>
            </table>
            <br>
            """
        else:
            html = f"""
            <table width="100%" border="0" cellpadding="4" cellspacing="0">
                <tr>
                    <td width="30"></td>
                    <td align="right">
                        <div style="background-color:rgba(255, 255, 255, 0.08); border-right: 3px solid #aaaaff; border-radius:5px; padding:8px; color:#ffffff; text-align:left;">
                            {text}
                        </div>
                    </td>
                    <td width="50" valign="top" align="center">
                        <b style="color:#aaaaff; font-size:12px;">MJC</b><br>
                        <span style="color:#666; font-size:10px;">{ts}</span>
                    </td>
                </tr>
            </table>
            <br>
            """
        
        self.chat_area.append(html)
        self.chat_area.moveCursor(QTextCursor.MoveOperation.End)

    def add_image_entry(self, sender, img_path):
        clean_path = os.path.abspath(img_path).replace("\\", "/")
        ts = time.strftime("%H:%M")
        html = f"""
        <table width="100%" border="0" cellpadding="4" cellspacing="0">
            <tr>
                <td width="50" valign="top" align="center">
                    <b style="color:#00d2ff; font-size:12px;">ART</b><br>
                    <span style="color:#666; font-size:10px;">{ts}</span>
                </td>
                <td align="left">
                    <img src='file:///{clean_path}' width='400' style='border:1px solid #00d2ff; border-radius:5px;'>
                </td>
                <td width="30"></td>
            </tr>
        </table>
        <br>
        """
        self.chat_area.append(html)
        self.chat_area.moveCursor(QTextCursor.MoveOperation.End)

    def refresh_theme(self):
        if os.path.exists(self.img_paths["bg"]):
            try:
                px = QPixmap(self.img_paths["bg"]).scaled(self.size(), Qt.AspectRatioMode.KeepAspectRatioByExpanding)
                p = QPalette(); p.setBrush(QPalette.ColorRole.Window, QBrush(px)); self.setPalette(p); self.setAutoFillBackground(True)
            except: pass

if __name__ == "__main__":
    app = QApplication(sys.argv); w = IsoldeWindow(); w.show(); sys.exit(app.exec())