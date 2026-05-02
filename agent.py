from langchain.agents import create_agent
from dotenv import load_dotenv
load_dotenv()
from langchain_mistralai import ChatMistralAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_web

llm=ChatMistralAI(model="mistral-small-2506")

#agent
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search]
    )

def build_reader_agent():
    return create_agent(
        model=llm,
        tools=[scrape_web]
    )

writter_prompt=ChatPromptTemplate.from_messages([
  ("system","You are an expert research writer. Write clear, structured, and insightful reports."),
  ("human",
   """Write a detailed research report on the topic below.
   
   Topic: {topic}
   Research: {research}
   Structure Requirements specified in the prompt:
   
   Include an Introduction.
   Provide Key Findings with a minimum of three well-explained points.
   Provide a Conclusion.
   List all sources used for the research.
   The tone must be detailed, factual, and professional."""),
])

writter_chain=writter_prompt|llm|(lambda x: x.content)

critic_prompt = ChatPromptTemplate.from_messages([
  ("system", "You are a critical research reviewer. Evaluate the report for accuracy, depth, and clarity. Provide a score from 1-10 and suggest improvements."),
  ("human", """Review the following research report:

  Topic: {topic}

  Report: {report}
   respond in exact format:
   score x/10,
   strength,
   area of improve,
   one line verdict
   """),
])

critic_prompt_chain=critic_prompt|llm|(lambda x: x.content)


