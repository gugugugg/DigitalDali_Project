import os
import json

# 图片文件夹路径
DATA_DIR = r"dataset/processed"
# 输出的清单文件名 (必须叫 metadata.jsonl)
METADATA_FILE = os.path.join(DATA_DIR, "metadata.jsonl")

data = []
valid_extensions = {".jpg", ".jpeg", ".png", ".webp"}

print(f"正在扫描 {DATA_DIR} ...")

for filename in os.listdir(DATA_DIR):
    ext = os.path.splitext(filename)[1].lower()
    if ext in valid_extensions:
        # 找到图片，找对应的 txt
        txt_name = os.path.splitext(filename)[0] + ".txt"
        txt_path = os.path.join(DATA_DIR, txt_name)
        
        if os.path.exists(txt_path):
            with open(txt_path, "r", encoding="utf-8") as f:
                caption = f.read().strip()
            
            # 加入清单
            data.append({"file_name": filename, "text": caption})
        else:
            print(f"⚠️ 警告: 没找到描述文件 {filename}")

# 写入 metadata.jsonl
with open(METADATA_FILE, "w", encoding="utf-8") as f:
    for entry in data:
        json.dump(entry, f)
        f.write("\n")

print(f"✅ 成功生成清单！共包含 {len(data)} 组数据。")
print(f"文件位置: {METADATA_FILE}")