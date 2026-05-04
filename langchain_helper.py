from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from dotenv import load_dotenv
import os 

load_dotenv()

openai_api_key=os.getenv("OPENAI_API_KEY")

def generate_company_name(segmento):
    llm = ChatOpenAI(
        model="gpt-3.5-turbo",
        temperature=0.7,
        openai_api_key=openai_api_key
    )

    chat_template = ChatPromptTemplate.from_messages([
        (
            "system", "Você é um agente de IA que sempre responde em português"
        ),
        (
            "human", "Gere 5 ideias de nomes para empresas do segmento {segmento}"
        )
    ])

    # Usando a nova sintaxe do LangChain (LCEL)
    # Adicionamos o StrOutputParser para pegar apenas o texto da resposta
    company_names_chain = chat_template | llm | StrOutputParser()
    
    response = company_names_chain.invoke({"segmento": segmento})

    # Retornamos um dicionário para que o front.py consiga acessar via ["company_names"]
    return {"company_names": response}

if __name__ == "__main__":
    resultado = generate_company_name("imobiliária")
    print(resultado["company_names"])
