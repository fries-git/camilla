import asyncio
from websockets.asyncio.server import serve
import json
import uuid
import importlib

clients = set()

def checkusername(username):
    with open("logins.txt", "r") as f:
        for line in f:
            stored_username = line.strip().split(":", 1)[0]
            if stored_username == username:
                return False
        return True

def trylogin(usr, pwd):
    with open("logins.txt", "r") as f:
        for line in f:
            username, password, uid = line.strip().split(":", 2)

            if usr == username and pwd == password:
                return uid
    return False

async def processmessages(websocket):
    clients.add(websocket)
    print(f"Client connected ({len(clients)} total)")

    try:
        async for message in websocket:
            try:
                data = json.loads(message)
            except:
                await websocket.send(json.dumps({"cmd": "error","value":"Improper command. Read docs for possible commands."}))
                return
            
            cmd = data["cmd"]

            if cmd == "send":
                channel = data["channel"]
                id = data["uid"]
                content = data["content"]

                if id and channel and content:
                    with open("logins.txt", "r") as f:
                        for line in f:
                            username, password, uid = line.strip().split(":", 2)
                            done = False
                            if uid == id:
                                done = True
                                for client in clients.copy():
                                    try:
                                        await client.send(message)
                                    except:
                                        clients.remove(client)
                                break
                    if not done:
                        await websocket.send(json.dumps({"cmd": "error","value":"This user ID doesn't exist."}))
                else:
                    await websocket.send(json.dumps({"cmd": "error","value":"Missing key information like channel/id/content."}))

            elif cmd == "login":
                username = data["username"]
                password = data["password"]
                if username and password:
                    id = trylogin(username, password)
                    await websocket.send(json.dumps({"cmd":"success","value":str(id)}))
                if id == False:
                    await websocket.send(json.dumps({"cmd": "error","value":"Improper login: username and password combination is incorrect."}))

            elif cmd == "register":
                username = data["username"]
                password = data["password"]

                if checkusername(username):
                    if username and len(password) > 4 and password:
                        with open("logins.txt", "a") as f:
                            id = uuid.uuid4()
                            f.write(f"{username}:{password}:{id}\n")
                            
                            await websocket.send(json.dumps({"cmd":"success","value":str(id)}))
                    else:
                        await websocket.send(json.dumps({"cmd": "error","value":"Missing username or password. 4 char password minimum."}))
                        
                else:
                    await websocket.send(json.dumps({"cmd": "error","value":"User already registered under this name."}))

            elif cmd == "getuser":
                id = data["uid"]
                with open("logins.txt", "r") as f:
                    for line in f:
                        done = False
                        username, password, uid = line.strip().split(":", 2)
                        if uid == id:
                            await websocket.send(json.dumps({"cmd":"success","value":str(username)}))
                            done = True
                            break
                    if not done:
                        await websocket.send(json.dumps({"cmd": "error","value":"This user ID doesn't exist."}))

                    

    finally:
        clients.remove(websocket)
        print(f"Client disconnected ({len(clients)} total)")

async def main():
    async with serve(processmessages, "localhost", 8765) as server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())