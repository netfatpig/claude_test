#!/usr/bin/env python3
from llama_cpp import Llama

# 加载模型（使用推荐的Q4_0量化版本）
model_path = "/home/liwei/models/qwen/Qwen2-0.5B-Instruct-GGUF/qwen2-0_5b-instruct-q4_0.gguf"

print("正在加载模型...")
llm = Llama(
    model_path=model_path,
    n_ctx=2048,  # 上下文窗口大小
    n_threads=8, # 使用8个CPU线程
    verbose=False
)
print("模型加载完成！\n")

# 测试对话
messages = [
    {"role": "system", "content": "你是一个有用的助手。"},
    {"role": "user", "content": "你好，请介绍一下你自己。"}
]

print("提问: 你好，请介绍一下你自己。")
print("回答: ", end="", flush=True)

output = llm.create_chat_completion(
    messages=messages,
    max_tokens=500,
    temperature=0.7,
    stream=True
)

for token in output:
    if token['choices'][0]['delta'].get('content'):
        print(token['choices'][0]['delta']['content'], end="", flush=True)

print("\n")
