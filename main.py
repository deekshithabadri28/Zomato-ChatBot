from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.chains import LLMChain
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(model = 'gpt-4o-mini')

memory = ConversationBufferMemory(memory_key = 'history', return_messages = True)

with open(r'Zomato Chatbot.txt', 'r') as file:
    SYSTEM_PROMPT = file.read()


prompt = ChatPromptTemplate([('system', SYSTEM_PROMPT),
                             MessagesPlaceholder(variable_name = 'history'),
                             ('human', '{query}')])

chatbot = LLMChain(llm = model, prompt = prompt, memory = memory)

while True:
    question = input("You: ")

    if question.lower() == 'bye':
        print("🤖:", 'Thank You. Have a nice day!')
        break
    response = chatbot.invoke(question)
    print("🤖:", response['text'])    
