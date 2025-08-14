from ollama import Client

# 连接本地 Ollama 服务（默认端口 11434）
client = Client(host="http://localhost:11434")

# 同步调用
response = client.chat(
    model="qwen3:30b",  # 替换为你的模型名
    messages=[{"role": "user", "content": "你好！你是谁？"}]
)
print(response["message"]["content"])
