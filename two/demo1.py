import os

from fastapi import FastAPI
from langchain.chains.summarize.map_reduce_prompt import prompt_template
from langchain_community.chains.pebblo_retrieval.models import Prompt
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate, ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage, SystemMessage
from langserve import add_routes

# 创建智谱AI LLM实例（确保 API Key 正确）
llm = ChatOpenAI(
    temperature=0.95,
    model="glm-4-plus",
    openai_api_key="97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1",  # 替换为你的实际 Key
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/"
)

# 调用大语言模型
msg = [SystemMessage(content="你是一个redis专家"),
       HumanMessage(content="redis有多少种基本数据类型，只说数量就行")]

resp = llm.invoke(msg)
print(resp)
print(resp.content)

# 简单的解析响应数据
parser = StrOutputParser()
return_str = parser.invoke(resp)
print(return_str)

# 定义提示模板
prompt_template = ChatPromptTemplate.from_messages([
    ('system', '你是一个{type1}专家'),
    ('user', '{type2}有多少种基本数据类型，只说数量就行')
])

# 得到链
chain = prompt_template | llm | parser

# 直接使用chain来调用
# print(chain.invoke(msg))
print(chain.invoke({'type1': 'java', 'type2': 'java'}))
print(chain.invoke({'type1': 'python', 'type2': 'python'}))
print(chain.invoke({'type1': 'c#', 'type2': 'c#'}))

# 部署我们的程序
# 他那fastAPI的应用
app = FastAPI(title='langchain第一次部署', version='1.0',description='描述')
# 添加路由
add_routes(
    app,
    chain,
    path="/chainDemo",
)

if __name__ == '__main__':
    import uvicorn

    uvicorn.run(app, host='localhost', port=8000)
