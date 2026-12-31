from langchain_openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

llm = OpenAI(model='gpt-3.5-turbo=instruct')

result = llm.invoke("What is the name of the Writer of Harry Potter Book")

print(result)