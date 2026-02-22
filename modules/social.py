import os
import time
import json
import random
from playwright.sync_api import sync_playwright

class DaliSocial:
    def __init__(self):
        # Cookie 保存路径
        self.cookie_file = "weibo_cookies.json"
        self.base_url = "https://weibo.com"

    def post_weibo(self, text, image_path):
        """
        全自动微博发布逻辑 (寄生模式)
        无需下载浏览器，直接调用本机的 Edge 或 Chrome
        """
        print(f">>> [Social] 正在尝试将杰作发布到虚空 (Weibo)...")
        
        try:
            with sync_playwright() as p:
                # =================================================================
                # 🚀 核心修改：跳过下载，直接“寄生”本机浏览器
                # =================================================================
                browser = None
                try:
                    # 优先尝试 Windows 自带的 Edge (最稳)
                    print(">>> [Social] 正在唤醒本机 Microsoft Edge...")
                    browser = p.chromium.launch(channel="msedge", headless=False, slow_mo=100)
                except Exception as e:
                    print(f"⚠️ [Social] 唤醒 Edge 失败 ({e})，尝试唤醒 Chrome...")
                    try:
                        browser = p.chromium.launch(channel="chrome", headless=False, slow_mo=100)
                    except Exception as e2:
                        print(f"❌ [Social] 无法找到 Edge 或 Chrome，请确认已安装浏览器: {e2}")
                        return False
                # =================================================================
                
                # 创建上下文
                context = browser.new_context(
                    viewport={'width': 1280, 'height': 800},
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
                )
                
                # 1. 尝试加载前世记忆 (Cookies)
                if os.path.exists(self.cookie_file):
                    try:
                        with open(self.cookie_file, 'r') as f:
                            cookies = json.load(f)
                        context.add_cookies(cookies)
                        print(">>> [Social] 已加载历史身份 (Cookies)。")
                    except Exception as e:
                        print(f"⚠️ [Social] Cookie 文件损坏: {e}")

                # 打开新页面
                page = context.new_page()
                
                # 2. 访问微博首页
                print(">>> [Social] 正在连接微博神经...")
                page.goto(self.base_url, timeout=60000)
                
                # 3. 登录检查与处理
                is_logged_in = False
                try:
                    # 尝试定位发布框 (textarea)
                    page.wait_for_selector("textarea", timeout=8000)
                    is_logged_in = True
                    print(">>> [Social] 身份验证通过：已登录。")
                except:
                    print("🚨 [Social] 未检测到登录状态！")
                    print(">>> [Social] 浏览器已弹出，请在 60 秒内【手动扫码登录】...")
                    
                    # 等待用户扫码，直到发布框出现
                    try:
                        page.wait_for_selector("textarea", timeout=60000)
                        is_logged_in = True
                        print(">>> [Social] 登录成功！")
                        
                        # 登录成功后，立即保存 Cookie
                        cookies = context.cookies()
                        with open(self.cookie_file, 'w') as f:
                            json.dump(cookies, f)
                        print(">>> [Social] 身份已持久化保存 (Cookie Saved)。")
                        
                    except:
                        print("❌ [Social] 登录超时，放弃本次发布。")
                        browser.close()
                        return False

                if not is_logged_in:
                    browser.close()
                    return False

                # 4. 开始表演：输入文字
                print(">>> [Social] 正在撰写日记...")
                try:
                    page.click("textarea")
                    page.keyboard.press("Control+A")
                    page.keyboard.press("Backspace")
                    page.keyboard.type(text[:140], delay=50) # 模拟打字
                except:
                    print("⚠️ [Social] 无法点击输入框，尝试直接注入...")
                
                # 5. 上传画作
                print(">>> [Social] 正在上传畸形杰作...")
                
                # 策略 A: 隐式上传 (最稳健)
                try:
                    # 直接寻找文件输入控件上传，不需要点击图标
                    page.set_input_files("input[type='file']", image_path)
                    print(">>> [Social] 图片已注入上传队列。")
                except:
                    print("⚠️ [Social] 无法定位上传框，尝试点击图标...")
                    # 备用：尝试点击图标
                    try:
                        page.click("i.woo-font--image", timeout=2000)
                    except:
                        # 尝试点击 title 为 图片 的 div
                        page.click("div[title='图片']", timeout=2000)
                    
                    # 再次尝试注入
                    page.set_input_files("input[type='file']", image_path)

                # 等待图片上传 (稍微久一点，防止网速慢)
                time.sleep(8)

                # 6. 点击发送
                print(">>> [Social] 正在点击发送...")
                try:
                    # 寻找包含“发送”文字的按钮 (最通用的方法)
                    # locator 会找所有包含文本的元素，我们取最后一个通常是按钮
                    send_btn = page.locator("button", has_text="发送").last
                    if send_btn.is_visible():
                        send_btn.click()
                        print("✅ [Social] 微博发布动作已执行！")
                    else:
                        # 备用选择器 (可能会变)
                        page.click("button.Tool_btn_1E1g9") 
                        print("✅ [Social] 微博发布动作已执行 (备用方案)！")
                except Exception as e:
                    print(f"⚠️ [Social] 发送按钮点击失败: {e}")

                # 保持浏览器开启一小会儿
                time.sleep(5)
                browser.close()
                return True

        except Exception as e:
            print(f"❌ [Social] 社交模块异常: {e}")
            return False

# 单元测试
if __name__ == "__main__":
    social = DaliSocial()
    # 只需要在目录下放一张 test.png 即可测试
    if not os.path.exists("test.png"):
        print("请先放一张 test.png 进行测试")
    else:
        social.post_weibo("这是来自 Digital Dali OS 的自动测试 (Edge 寄生模式)。 #AIArt", os.path.abspath("test.png"))