# 导入调用模型需要的库
from openai import OpenAI

# ====================== 配置区（小白只需要改这里！）======================
# 替换成你自己的 DeepSeek API Key
API_KEY = "sk-e30b7f17159e406d8373d2d3e075be05"
# 固定配置，不用修改
BASE_URL = "https://api.deepseek.com"
MODEL_NAME = "deepseek-chat"
# ======================================================================

# 初始化客户端
client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def simple_chatbot():
    """简单聊天机器人：接收用户问题 → 调用模型 → 输出回复"""
    print("=== 简单Chatbot已启动（输入 exit 退出）===")
    
    while True:
        # 1. 获取用户输入的问题
        user_input = input("\n你：")
        
        # 输入exit退出程序
        if user_input.lower() == "exit":
            print("机器人：再见！")
            break
        
        try:
            # 2. 调用DeepSeek模型
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[{"role": "user", "content": user_input}]
            )
            
            # 3. 获取并打印模型回复
            bot_reply = response.choices[0].message.content
            print(f"机器人：{bot_reply}")
            
        except Exception as e:
            # 报错提示（小白友好）
            print(f"出错啦！原因：{str(e)}")
            print("检查一下API Key是否填写正确~")

# 运行机器人
if __name__ == "__main__":
    simple_chatbot()
