import os
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage

# 创建智谱AI LLM实例（确保 API Key 正确）
llm = ChatOpenAI(
    temperature=0.95,
    model="glm-4-plus",
    openai_api_key="97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1",  # 替换为你的实际 Key
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/"
)

# 创建消息
messages = [
    SystemMessage(content="你是会玩原神的"),
    HumanMessage(content="请介绍一下原神班尼特的定位")
]

response = llm.invoke(messages)
print(response.content)