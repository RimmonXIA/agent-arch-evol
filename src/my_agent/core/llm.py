import os
from dotenv import load_dotenv

from openai import OpenAI



def chat(message: str) -> str:
    load_dotenv()
    client = OpenAI(
        api_key=os.environ["DEEPSEEK_API_KEY"],
        base_url="https://api.deepseek.com"
        
    )

    response = client.chat.completions.create(
        model=os.getenv("AGNO_DEFAULT_MODEL", "deepseek-v4-flash"),
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": message}
        ]
    )

    content = response.choices[0].message.content
    if content is None:
        raise RuntimeError("LLM returned None")
    return content



if __name__ == "__main__":
    print(chat("What is the capital of France?"))
