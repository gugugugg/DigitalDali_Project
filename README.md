# Digital Isolde — Local Multimodal Art Agent

Digital Isolde 是一个运行在本地设备上的多模态创作 Agent 原型：本地语言模型负责对话与提示词生成，Diffusers 视觉管线负责图像生成，PyQt6 提供桌面交互界面。

## What it demonstrates

- **Agent loop**：用户输入、状态更新、语言模型响应和可选绘画任务组成完整交互闭环；
- **多进程模型隔离**：文本模型通过独立 worker 进程运行，主界面以 JSON 行协议通信；
- **多模态编排**：对话上下文与内部状态生成视觉提示词，再交给 Stable Diffusion 管线；
- **资源受限推理**：支持 attention slicing、CPU offload 和惰性 CUDA 加载；
- **本地可观测性**：保存心跳、运行日志和生成结果，便于调试异步任务。

## Architecture

```mermaid
flowchart LR
    U["PyQt6 UI"] --> B["State / persona controller"]
    U --> W["Local LLM worker"]
    B --> W
    W --> P["Visual prompt"]
    P --> D["Diffusers pipeline"]
    D --> G["Local gallery"]
    G --> U
```

## Repository structure

```text
app_gui.py          desktop entry point and task orchestration
modules/brain.py    time-aware state and trigger policy
modules/writer.py   local LLM subprocess client
modules/painter.py  Diffusers image generation pipeline
modules/logger.py   local interaction logs
training_tools/     captioning, dataset preparation and LoRA training scripts
scripts/            environment and maintenance utilities
```

## Setup

Requirements:

- Python 3.10+
- PyTorch with a backend appropriate for your hardware
- a local GGUF language model and compatible worker dependencies
- a Diffusers-compatible image model

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Place local models outside Git history and update the paths in `config.py`:

```text
model_llama3/     local GGUF language model
sd_base/          Diffusers base model
gallery/          generated images
```

Then start the desktop app:

```bash
python app_gui.py
```

## LoRA workflow

`training_tools/` contains an experimental image captioning and LoRA training path. Treat data preparation, training and inference as separate stages, record the model and dataset licenses, and keep checkpoints outside Git.

## Current limitations

- Model paths and several GPU parameters are still configured in code rather than a typed configuration file.
- The desktop workflow assumes a compatible local model worker and has not been packaged for one-command installation.
- Generated-image quality has not been evaluated with a fixed public benchmark.
- Historical commits contain development artifacts; new data, weights, logs and caches are excluded by `.gitignore`.

## Responsible use

Only use images and model weights you are licensed to process. Generated content should be reviewed before publication, and the project does not claim that a named artist's style or identity is reproduced exactly.
