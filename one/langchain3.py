# 使用提示模板

from langchain_community.chat_message_histories import ChatMessageHistory
from langchain_core.messages import HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.runnables import RunnableWithMessageHistory
from langchain_openai import ChatOpenAI

# 创建LLM
llm = ChatOpenAI(
    model="glm-4-plus",
    openai_api_key="97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1",
    openai_api_base="https://open.bigmodel.cn/api/paas/v4/"
)

# 创建提示模板
prompt = ChatPromptTemplate.from_messages([
    ('system', '你是一个乐于助人的助手。用{language}尽你所能回答所有问题。'),
    MessagesPlaceholder(variable_name='my_msg')
])

# 得到链
chain = prompt | llm

# 保存聊天的历史记录
store = {}  # 所有用户的聊天记录都保存到store。key:sessionId,value: 历史聊天记录对象


# 此函数预期将接收一个session_id并返回一个消息历史记录对象
def get_session_history(session_id: str):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


do_message = RunnableWithMessageHistory(
    chain,
    get_session_history,
    input_messages_key='my_msg'  # 每次聊天时候发送msg的key
)

config = {'configurable': {'session_id': 'zs1234'}}  # 给当前会话定义一个sessionId

# 第一轮对话
resp1 = do_message.invoke(
    {'my_msg': [HumanMessage(content='你好啊！ 我是LAOXIAo')],
     'language': 'zh-CN'},
    config=config
)

print(resp1.content)

# 第二轮对话
resp2 = do_message.invoke(
    {'my_msg': [HumanMessage(content='今天天气好吗')],
     'language': 'zh-CN'},
    config=config
)

print(resp2.content)

# 第三轮对话
resp3 = do_message.invoke(
    {'my_msg': [HumanMessage(content='吃烤肉吗')],
     'language': 'zh-CN'},
    config=config
)

print(resp3.content)

config = {'configurable': {'session_id': 'zs1234'}}
for resp in do_message.stream({'my_msg': [HumanMessage(content='请给我讲个笑话')], 'language': 'zh-CN'},
                              config=config):
    print(resp.content, end='——')
