import asyncio
import websockets

async def test_ws():
    async with websockets.connect("ws://localhost:8000/ws/metrics") as ws:
        for _ in range(3):
            print(await ws.recv())

asyncio.run(test_ws())