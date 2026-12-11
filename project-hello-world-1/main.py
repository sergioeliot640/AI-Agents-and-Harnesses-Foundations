from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
load_dotenv()


def main():
    print("Hello from AI Agents and Harnesses Foundations!")

    information= """
Tod Sacerdoti is an American businessperson and investor. He is the founder and CEO of Pipedream. He is also a general partner at Flex Capital.[1] Sacerdoti previously founded and was CEO of BrightRoll from 2006 until its acquisition by Yahoo! for $640 million in 2014. Following the acquisition, he was Vice President of Display and Video Advertising Products at Yahoo until 2017.[2][3]
    """

    summary_template = """
    given the information {cool_info} about a person I want you to create:


    1. A short summary
    2. Two interesting facts about them
    """

    summary_prompt_template = PromptTemplate(
        template=summary_template,
        input_variables=["cool_info"]
    )

    llm = ChatOpenAI(temperature=0, model="gpt-5.6-sol")
    #llm = ChatOllama(temperature=0, model="gemma4")
    chain = summary_prompt_template | llm
    response = chain.invoke(input={"cool_info": information})
    print(response.content)

if __name__ == "__main__":
    main()
