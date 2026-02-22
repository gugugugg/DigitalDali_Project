import gradio as gr
import os
import time
from modules.writer import DaliWriter
from modules.brain import DaliBrain

# 环境变量设置
os.environ["HTTP_PROXY"] = ""
os.environ["HTTPS_PROXY"] = ""

# 初始化组件
print(">>> [Chat] 正在初始化聊天通道...")
writer = DaliWriter()
brain = DaliBrain()

# 加载模型
if not writer.load():
    print("❌ 语言模型加载失败，无法启动聊天。")
    exit()

def respond(message, chat_history, mood_override):
    """
    聊天核心逻辑
    message: 用户输入
    chat_history: Gradio 自动维护的历史
    mood_override: 用户手动调节的情绪 (模拟摸头或激怒)
    """
    # 1. 获取当前环境感知 (虽然是聊天，但她依然受天气影响)
    signals = brain.sense_world()
    
    # 2. 决定最终情绪 (环境 + 用户滑块)
    # 如果用户滑块在中间，就用环境情绪；如果拉到两端，就强制覆盖
    current_mood = signals['mood']
    if mood_override > 0.8:
        current_mood = "FEVERISH (被激怒/狂热)"
    elif mood_override < 0.2:
        current_mood = "MEDITATIVE (极度冷静/冷漠)"

    # 3. 生成回复
    # 在这里，我们把一些环境信息偷偷塞进 prompt，让她知道现在几点了
    context_message = f"[{signals['time']} | {signals['weather']}] {message}"
    
    # 获取回复
    # 注意：gradio 的 history 格式如果是 [[user, bot], ...]，我们需要传入 writer
    bot_message = writer.chat_interaction(context_message, chat_history, mood=current_mood)
    
    # 4. 返回
    # Gradio 的 Chatbot 组件会自动更新 history，我们只需要返回更新后的列表
    chat_history.append((message, bot_message))
    return "", chat_history

# --- UI 构建 ---
with gr.Blocks(theme=gr.themes.Soft(), title="Talk to Isolde") as demo:
    gr.Markdown("# 💬 与伊索尔德对话 (Connect to Isolde)")
    gr.Markdown("注意：她是你的镜像，如果你傲慢，她会更傲慢；如果你真诚，她可能会……手下留情。")
    
    with gr.Row():
        with gr.Column(scale=3):
            # =================================================================
            # 🛠️ 修正点：移除了 bubble_full_width 参数
            # =================================================================
            chatbot = gr.Chatbot(
                height=600, 
                label="伊索尔德 (Isolde)", 
                avatar_images=(None, "avatar.png") # 如果报错，可以把这行也删掉
            )
            
            msg = gr.Textbox(label="输入你的话 (按回车发送)", placeholder="喂，伊索尔德...")
            
            with gr.Row():
                clear = gr.Button("清除记忆 (Clear)")
                send = gr.Button("发送 (Send)", variant="primary")

        with gr.Column(scale=1):
            gr.Markdown("### 🎛️ 情感干扰")
            gr.Markdown("通过滑块，你可以试图干预她的情绪芯片。")
            mood_slider = gr.Slider(0, 1, value=0.5, label="情绪施压 (冷静 <--> 狂热)")
            
            gr.Markdown("### 🧠 实时状态")
            # 注意：此处直接调用函数显示静态值，刷新需点击按钮
            status_display = gr.JSON(label="她的大脑读数", value=brain.sense_world())
            
            refresh_btn = gr.Button("刷新状态")
            # 绑定刷新事件
            refresh_btn.click(brain.sense_world, outputs=status_display)

    # 绑定事件
    # 注意：Gradio 的事件传递需要对应 inputs 和 outputs
    msg.submit(respond, inputs=[msg, chatbot, mood_slider], outputs=[msg, chatbot])
    send.click(respond, inputs=[msg, chatbot, mood_slider], outputs=[msg, chatbot])
    clear.click(lambda: None, None, chatbot, queue=False)

if __name__ == "__main__":
    # 为了防止端口冲突，这里也可以指定一个新端口
    demo.launch(server_name="127.0.0.1", inbrowser=True)