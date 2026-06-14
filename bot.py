import pyautogui
import time
import pyperclip
from openai import OpenAI

client = OpenAI(
    api_key="OPENAI_API_KEY",
)

def is_last_message_from_sender(chat_log, sender_name="Name of Sender"):
    message = chat_log.strip().split("/n")

    for message in reversed(message):
        parts = message.split(": ", 2)
        if len(parts) >= 3:
            timestamp, sender, content = parts
            if sender.strip() == sender_name:
                return True
            else:
                return False
    return False


pyautogui.click(1112, 1160)

while True:
    # Step 1: Wait for the app/window to open
    time.sleep(1)

    # Step 2: Drag to select text
    pyautogui.moveTo(659, 171)
    pyautogui.dragTo(1898, 1116, duration=1.0, button='left')

    # Step 3: Copy to clipboard (Ctrl + C)
    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)
    pyautogui.click(1898, 1116)

    # Step 4: Get text from clipboard
    chat_history = pyperclip.paste()
    print(chat_history)

    if is_last_message_from_sender(chat_history):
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
                {"role": "user", "content": chat_history}
            ]
        )

        response = completion.choices[0].message.content
        pyperclip.copy(response)

        # Step 5: Click at target location
        pyautogui.click(1120, 1158)
        time.sleep(1)

        # Step 6: Paste text and press Enter
        pyautogui.hotkey('ctrl', 'v')
        time.sleep(1)
        pyautogui.press('enter')
