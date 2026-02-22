import torch
import time

print(">>> 正在测试 RTX 5060 的张量计算能力...")

try:
    # 1. 创建两个随机的大矩阵，并扔给显卡
    # 这里的 .cuda() 就是关键，看能不能搬运数据
    a = torch.randn(5000, 5000).cuda()
    b = torch.randn(5000, 5000).cuda()
    
    print(">>> 数据已加载到显存，准备开始矩阵乘法...")
    
    # 2. 记录时间，做一次矩阵乘法
    start_time = time.time()
    c = torch.matmul(a, b)
    torch.cuda.synchronize() # 等待计算真正结束
    end_time = time.time()
    
    print(f"✅ 计算成功！")
    print(f">>> 耗时: {end_time - start_time:.4f} 秒")
    print(f">>> 结果形状: {c.shape}")
    print(">>> 结论：你可以忽略那个 Warning，直接开始开发！")

except Exception as e:
    print("\n❌ 计算失败！")
    print(f"错误信息: {e}")
    print(">>> 结论：我们需要升级 CUDA 版本。")