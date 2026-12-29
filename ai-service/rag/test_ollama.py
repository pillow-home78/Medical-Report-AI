
import requests

url = "http://localhost:11434/api/generate"

payload = {
    "model": "qwen2.5:3b",
    "prompt": "Explain a CBC blood test in simple language.",
    "stream": False
}

response = requests.post(url, json=payload, timeout=120)

if response.status_code == 200:
    result = response.json()
    print("QWEN RESPONSE:")
    print(result["response"])
else:
    print("Error:", response.text)
