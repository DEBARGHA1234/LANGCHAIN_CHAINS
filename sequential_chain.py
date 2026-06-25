from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env file
load_dotenv()

# Define the prompt template
prompt1 = PromptTemplate(
    template='Generate a detailed report on {topic}',
    input_variables=['topic']
)
prompt2 = PromptTemplate(
    template='Generate 5 most important points about {text}',
    input_variables=['text']
)

# Initialize the Groq model (e.g., using Llama 3.3)
model = ChatGroq(model="llama-3.3-70b-versatile")

# Setup the output parser
parser = StrOutputParser()

# Combine them into a chain using LCEL (LangChain Expression Language)
chain = prompt1 | model | parser | prompt2 | model | parser

# Invoke the chain
response = chain.invoke({'topic': 'messi'})
print(response)
chain.get_graph().print_ascii()