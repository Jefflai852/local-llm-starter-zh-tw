"""使用 Ollama 本機 API 進行單次問答，僅需 Python 3。"""
import http.client
import json


def ask(question):
    client = http.client.HTTPConnection("127.0.0.1", 11434, timeout=180)
    try:
        body = json.dumps({"model": "my-tw", "prompt": question, "stream": False})
        client.request("POST", "/api/generate", body, {"Content-Type": "application/json"})
        reply = client.getresponse()
        if reply.status == 404:
            return "找不到 my-tw，請先執行 ollama create my-tw -f Modelfile"
        data = json.load(reply)
        if reply.status != 200:
            return data.get("error", "請檢查 Ollama 狀態")
        return data["response"]
    finally:
        client.close()


if __name__ == "__main__":
    try:
        prompt = input("想問什麼？ ").strip()
        if prompt:
            print(ask(prompt))
    except (OSError, http.client.HTTPException, ValueError, KeyError):
        print("無法取得回答。請開啟 Ollama，執行 ollama list 並確認有 my-tw。")
