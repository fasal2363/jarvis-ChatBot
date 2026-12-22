import dotenv as de
import os
import time
from openai import OpenAI
import tiktoken


de.load_dotenv()

#main class
class ChatBot:
    def __init__(self):
        self.llm = OpenAI(
            api_key=os.getenv('GROQ_API_KEY'),
            base_url='https://api.groq.com/openai/v1'
        )
        #instrunction for model(prompt engineering)
        self.msgs = [{
            'role': 'system',
            'content': '''you are a helpfull assistant.your name is jarvis.
            indroduce yourself in the first message. 
            give short and helpfull answers'''
        }
        ]

        self.total_token = 0


    #sliding window method of message storing 
    def trim_msg(self, max_num = 4):
        if len(self.msgs) <= max_num:
            return
        system_msg = [m for m in self.msgs if m ['role'] == 'system']
        other_msg = [m for m in self.msgs if m ['role'] != 'system']

        trimmed_msg = other_msg[-max_num:]
        self.msgs = [*system_msg, *trimmed_msg ]


    #bot or ai model funtion
    def bot(self, message):
        self.msgs.append({
            'role': 'user',
            'content': message
        })

        response = self.llm.chat.completions.create(
            model='openai/gpt-oss-20b',
            messages=self.msgs,
            stream = True
            )

        #streaming of responses
        response_text = ''
        for chunk in response:
            if chunk.choices:
                delta = chunk.choices[0].delta.content
                if delta:
                    print(delta, end='', flush=True)
                    response_text += delta
                    time.sleep(0.05)

            if chunk.usage:
                self.total_token += chunk.usage.total_tokens
                
        print()

        #response of model or chatbot ai
        self.msgs.append({
            'role': 'assistant',
            'content': response_text
        })

        self.trim_msg()
        return response_text
    
    #chat funtion(all the terminal chats funtion are work from heare)
    def chat(self):

        #text encode to token (tokenaizer of ope ai)
        enc = tiktoken.get_encoding('cl100k_base')

        #loop for continue tha chat
        while True:

            #user input
            user_input = input('ask somthing : (use "q" to terminate)').strip()

            #for ext the chat
            if user_input.lower() == 'q':
                break

            #to find and print the length of user input
            token_count = len(enc.encode(user_input))
            print(token_count)

            if token_count > 300 :
                print("your token limit hited")
                continue

            self.bot(user_input)

    #to print token count and history to observe the model
    def report(self):
        for message in self.msgs:
            print(message)
        print('you consumed', self.total_token, 'tokens')

    
        

#main funtion
def main():
    bot = ChatBot()
    bot.chat()
    bot.report()
    print('thankyou and have nice day')



if __name__ == '__main__':     # skipped on import, runs only when file is run directly
    main()
