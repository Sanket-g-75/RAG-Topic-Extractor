
import requests
import subprocess
import time
import yaml

from langchain_ollama import ChatOllama

with open('config.yaml','r') as f:
    config = yaml.safe_load(f)


try:
    requests.get("http://localhost:11434", timeout=2)

except:
    print("Starting Ollama Server...")

    subprocess.Popen(
        ["ollama", "serve"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    while True:
        try:
            requests.get("http://localhost:11434", timeout=2)
            break
        except:
            time.sleep(1)

print("Ollama Ready")


model = ChatOllama(
    model="phi3:mini",
    temperature=0
)

response = model.invoke("Hi, introduce yourself")
print(response.content)