from openai import OpenAI

#pip install openai

client = OpenAI(
    api_key = "OPENAI_API_KEY",
)

command = '''
     ----- CHATS -----
'''

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
                {
                    "role": "system",
                    "content": "You are person named Karthik who speaks hindi as well as english. "
                               "You are from INDIA and you are a coder. "
                               "You analyze chat history and respond like Karthik. "
                               "Output should be the next chat response (text message only)"
                },
                {"role": "user", "content": command}
            ]
)

print(completion.choices[0].message.content)