import httpx

BASE_URL = "https://bridge.luxiacloud.com"
CHAT_URL = f"{BASE_URL}/luxia/v1/chat"
MODEL = "luxia3-llm-8b-0731"


class AiService:
    def __init__(self, api_key: str):
        self.api_key = api_key

    async def hello(self, message: str = "What your Name"):
        headers = {"apikey": self.api_key}
        body = {
            "model": MODEL,
            "messages": [{"role": "user", "content": message}],
        }
        async with httpx.AsyncClient() as client:
            response = await client.post(CHAT_URL, headers=headers, json=body, timeout=60)
        response.raise_for_status()
        return response.json()
