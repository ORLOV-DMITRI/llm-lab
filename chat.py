from openai import OpenAI

PROVIDERS = {
    "ollama": {"base_url": "http://localhost:11434/v1",
               "api_key": "ollama",
               "model": "llama3.2:1b"},
    "lmstudio": {"base_url": "http://localhost:1234/v1",
                 "api_key": "lm-studio",
                 "model": "local-model"},
}


def ask(question, provider="ollama"):
    cfg = PROVIDERS[provider]
    client = OpenAI(base_url=cfg["base_url"], api_key=cfg["api_key"])
    stream = client.chat.completions.create(
        model=cfg["model"],
        messages=[{"role": "user", "content": question}],
        stream=True,
    )
    answer = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
            answer += delta
    print()
    return answer


while True:
    try:
        ask(input("Вы: "))
        print()
    except (KeyboardInterrupt, EOFError):
        break
