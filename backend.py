#!/usr/bin/env python3
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from llama_cpp import Llama
import os
import json

app = FastAPI(title="Qwen Chat Assistant")

app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
async def root():
    return FileResponse("static/index.html")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model_path = "/home/liwei/models/qwen/Qwen2___5-0___5B-Instruct-GGUF/qwen2.5-0.5b-instruct-q4_k_m.gguf"

print("正在加载Qwen 4bit量化模型...")
llm = Llama(
    model_path=model_path,
    n_ctx=2048,
    n_threads=8,
    verbose=False
)
print("模型加载完成！")

class ChatRequest(BaseModel):
    messages: list
    max_tokens: int = 500
    temperature: float = 0.7

async def generate_stream(request: ChatRequest):
    try:
        output = llm.create_chat_completion(
            messages=request.messages,
            max_tokens=request.max_tokens,
            temperature=request.temperature,
            stream=True
        )

        for token in output:
            if token['choices'][0]['delta'].get('content'):
                content = token['choices'][0]['delta']['content']
                yield f"data: {json.dumps({'content': content}, ensure_ascii=False)}\n\n"
        yield "data: [DONE]\n\n"
    except Exception as e:
        yield f"data: {json.dumps({'error': str(e)}, ensure_ascii=False)}\n\n"

@app.post("/api/chat")
async def chat(request: ChatRequest):
    return StreamingResponse(
        generate_stream(request),
        media_type="text/event-stream"
    )

@app.get("/api/health")
async def health():
    return {"status": "ok", "model": "Qwen2-0.5B-Instruct-Q4_0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
