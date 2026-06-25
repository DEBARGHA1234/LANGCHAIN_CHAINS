from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

# Define the prompt template
prompt = PromptTemplate(
    template='Generate 5 interesting facts about {topic}',
    input_variables=['topic']
)

# Initialize the Groq model (e.g., using Llama 3.3)
model = ChatGroq(model="llama-3.3-70b-versatile")

# Setup the output parser
parser = StrOutputParser()

# Combine them into a chain using LCEL (LangChain Expression Language)
chain = prompt | model | parser

# Invoke the chain
response = chain.invoke({'topic': 'cricket'})
print(response)