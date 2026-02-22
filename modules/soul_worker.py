import os
import sys
import json

# 🚀 【第一优先级】在加载任何库前物理屏蔽显卡，防止 sm_120 探测崩溃
os.environ["CUDA_VISIBLE_DEVICES"] = ""
os.environ["GGML_CUDA_DISABLE"] = "1"
os.environ["GGML_VULKAN_DISABLE"] = "1"

try:
    from llama_cpp import Llama
except ImportError:
    print(json.dumps({"error": "未安装 llama-cpp-python"}), flush=True)
    sys.exit(1)

def run_soul():
    """独立灵魂进程逻辑"""
    if len(sys.argv) < 2:
        sys.exit(1)
    
    model_path = sys.argv[1]
    
    try:
        # 🚀 极限稳定性：禁用所有内存映射，彻底避开 Access Violation
        llm = Llama(
            model_path=model_path,
            n_gpu_layers=0,      # 强制 CPU 模式
            n_ctx=2048,
            use_mmap=False,      # 关键：解决 0x0 报错
            use_mlock=False,
            verbose=False
        )
        # 向主进程发送就绪信号
        print("READY", flush=True)
    except Exception as e:
        print(json.dumps({"error": f"Llama 加载失败: {str(e)}"}), flush=True)
        sys.exit(1)
    
    # IPC 通信循环：监听 stdin，输出结果到 stdout
    while True:
        try:
            line = sys.stdin.readline()
            if not line: break
            
            request = json.loads(line)
            messages = request.get("messages", [])
            
            res = llm.create_chat_completion(messages=messages, max_tokens=300)
            content = res['choices'][0]['message']['content'].strip()
            print(json.dumps({"content": content}), flush=True)
        except Exception as e:
            print(json.dumps({"error": str(e)}), flush=True)

if __name__ == "__main__":
    run_soul()