from langchain_core.documents import Document
from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings

# 设置智谱AI的API参数
openai_api_key = "97b9526725234ab98bdc36536f78c45d.qge5iGM5zi2UF9F1"  # 替换为您的实际Key
openai_api_base = "https://open.bigmodel.cn/api/paas/v4/"

# 构造文档
documents = [
    Document(page_content="狗是很好的伴侣，以忠诚和友善而闻名。", metadata={"source": "mammal-pets-doc"}),
    Document(page_content="猫是独立的宠物，经常享受自己的空间。", metadata={"source": "mammal-pets-doc"}),
    Document(page_content="金鱼是深受初学者欢迎的宠物，需要相对简单的护理。", metadata={"source": "fish-pets-doc"}),
    Document(page_content="鹦鹉是一种聪明的鸟类，能够模仿人类的语言。", metadata={"source": "bird-pets-doc"}),
    Document(page_content="兔子是群居动物，需要足够的空间来跳跃。", metadata={"source": "mammal-pets-doc"}),
]

# 初始化智谱AI的嵌入模型
embedding = OpenAIEmbeddings(
    openai_api_key=openai_api_key,
    openai_api_base=openai_api_base,
    model="embedding-2"  # 智谱AI的嵌入模型名称
)

# 初始化向量库
vectorstore = Chroma.from_documents(
    documents=documents,
    embedding=embedding,
    persist_directory="./chroma_db"  # 可选：指定持久化路径
)

# 执行查询
result = vectorstore.similarity_search_with_score("猫")
print(result)