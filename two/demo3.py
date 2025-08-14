# from modelscope import snapshot_download
from modelscope import snapshot_download
from modelscope import AutoModelForCausalLM,AutoTokenizer

# model_dir = snapshot_download("Qwen/Qwen2.5-0.5B-Instruct")
# model_dir  = snapshot_download('deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B',cache_dir='./my_model')
# print(f"模型{model_dir}下载")

from modelscope.hub.snapshot_download import snapshot_download

model_dir = snapshot_download('qwen/Qwen-7B',
                              cache_dir='./my_model',
                              revision='master')
