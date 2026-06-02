import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

def main():
    client = initialize_client()
    mode = get_mode()
    question = get_question(mode)

    response = get_response(client, mode, question)
    
    print(response)

def initialize_client():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")
    client = genai.Client(api_key=api_key)
    return client

def get_mode():
    print("Select a tool: ")
    print("1 | Summarize")
    print("2 | Explain")
    print("3 | Rewrite")
    print("4 | Generate ideas")
    try:
        mode = int(input("> "))
    except ValueError:
        print("Enter a number.")
        return
    return mode

def get_question(mode):
    return input(f"{mode}: ")

def get_prompt_style(mode: int) -> str:
    match mode:
        case 1:
            return "You are a summarizer. Summarize the following text clearly and concisely"
        case 2:
            return "You are a teacher. Explain the following text in simple terms"
        case 3:
            return "You are an editor. Rewrite the following text for clarity and readability"
        case 4:
            return "You are a brainstorming assistant. Generate useful ideas from the following text"
        case _:
            return "None"

def get_response(client, mode, question: str) -> str:
    prompt_style = get_prompt_style(mode)
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"{prompt_style}.\n\nIn less than 1000 tokens, address this: {question}"
        )
    return response.text

if __name__ == "__main__":
    main()
