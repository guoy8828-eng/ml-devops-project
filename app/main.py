from fastapi import FastAPI
import uvicorn

app = FastAPI(title="ML DevOps Test", version="1.0.0")

@app.get("/")
async def root():
    return {"message": "Hello World", "status": "success"}

@app.get("/health")
async def health():
    return {"status": "healthy", "timestamp": "2025-01-15"}

@app.get("/test")
async def test():
    return {"test": "ok", "data": [1, 2, 3]}

if __name__ == "__main__":
    print("🚀 启动 FastAPI 服务器...")
    print("📚 文档地址: http://localhost:8000/docs")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)