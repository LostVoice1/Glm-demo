

from zhipuai import ZhipuAI
import os

# 使用GLM自己的

api_key = os.getenv('API_KEY')
# 使用环境变量的API_KEY
print(api_key)
# 输出下

client = ZhipuAI(api_key=api_key)
# 创建一个客户端 api_key指定下
response = client.chat.completions.create(
    model='glm-4-plus',
    messages=[
        {'role': "user", 'content': '今天2022年7月29日说下今天金牛座的运势'}
    ],
    # stream=True
)

print(response)
print(response.choices[0].message.content)
