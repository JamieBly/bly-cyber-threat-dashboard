from fastapi import FastAPI, WebSocket

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Cyber Threat Intelligence Dashboard API"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    while True:
        # For now we just send fake alerts
        await websocket.send_text("🚨 Suspicious activity detected")

        # wait a bit before next message
        import asyncio
        await asyncio.sleep(5)