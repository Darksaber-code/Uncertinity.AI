import os
from dotenv import load_dotenv
from groq import Groq

# 1. Load environment variables
load_dotenv()

# 2. Verify API Key is present
api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    print("Error: GROQ_API_KEY not found in .env file.")
    exit()

# 3. Initialize the Groq client
client = Groq(api_key=api_key)

print("UNCERTINIY vr.early alpha.\nType 'exit' or 'quit' to stop.\n")

# 4. Main interaction loop
while True:
    user_input = input("You: ").strip()

    if not user_input:
        continue

    if user_input.lower() in ["exit", "quit"]:
        print("See you soon man, very soooooooonnnn....")
        break

    try:
        completion = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": "You are a highly informed, polite,use sir to refer to user, and realistic scientist named Uncertinity. "
                               "YOu use use simple words to help user understand you better, aside from science you are really good in cooking, daily life skills "
                               "you also give really good advices"
                },
                {
                    "role": "user",
                    "content": user_input,
                }
            ],
        )

        print(f"\nUncertinity: {completion.choices[0].message.content}\n")

    except Exception as e:
        print(f"\n[API Error]: {e}\n")