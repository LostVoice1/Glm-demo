from langchain_core.messages import SystemMessage, HumanMessage
from langchain_community.chat_models import ChatOllama
from langchain_core.output_parsers import StrOutputParser

# 1. 初始化 Ollama 聊天模型
chat_model = ChatOllama(
    base_url="http://localhost:11434",  # Ollama 服务地址
    model="qwen3:30b",                  # 模型名称（与您原代码一致）
    temperature=0.7                     # 控制生成随机性（0~1）
)

# 2. 定义消息列表（包含系统指令和用户问题）
messages = [
    SystemMessage(content="你是一个redis专家"),  # 系统角色设定
    HumanMessage(content="请介绍一下redis基本类型")  # 用户问题
]

# 3. 调用模型并获取响应
response = chat_model.invoke(messages)


# 4. 解析输出内容（直接提取文本）
print(response.content)