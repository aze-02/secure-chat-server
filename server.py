import asyncio
import websockets
import json
import os

connected_users = {}

async def handler(websocket):
    try:
        async for message in websocket:
            data = json.loads(message)
            action = data.get("action")

            if action == "register":
                user_id = data["user_id"]
                connected_users[user_id] = websocket
                print(f"{user_id} connected")

            elif action == "send":
                target = data["to"]
                if target in connected_users:
                    await connected_users[target].send(json.dumps({
                        "from": data["from"],
                        "message": data["message"]
                    }))
    except:
        pass
    finally:
        for user_id, ws in list(connected_users.items()):
            if ws == websocket:
                del connected_users[user_id]
                print(f"{user_id} disconnected")

async def main():
    port = int(os.environ.get("PORT", 8765))
    async with websockets.serve(handler, "0.0.0.0", port):
        print(f"Server started on port {port}")
        await asyncio.Future()

asyncio.run(main())
