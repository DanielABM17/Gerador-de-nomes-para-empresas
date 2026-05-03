from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage

from dotenv import load_dotenv
import os 

load_dotenv()

openai_api_key=os.getenv("OPENAI_API_KEY")

def generate_company_name():
    llm = ChatOpenAI(
     model="gpt-3.5-turbo",
     temperature=0.7,
     openai_api_key=openai_api_key
    )

    company_name= llm.invoke(
        [
            SystemMessage(
                content="Você e um assistente de IA que sempre responde em português do Brasil"
            ),
            HumanMessage(
                content="Gere 5 ideias para nomes de empresas no segmento pets"
            )
        ]
    )

    return company_name

if __name__ == "__main__":
    resultado = generate_company_name()
    print(resultado.content)
