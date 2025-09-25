from dotenv import load_dotenv , find_dotenv
from langchain_anthropic import ChatAnthropic
from langchain.agents import tool, create_tool_calling_agent, AgentExecutor, load_tools
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.prompts import PromptTemplate                          
from langchain.memory import ConversationBufferMemory
from langchain.agents.agent_types import AgentType
from datetime import datetime
from pypdf import PdfReader
import pandas as pd 
import os
import re

load_dotenv(find_dotenv())


#Extract info from pdf file
def get_pdf_text(pdf_doc):
    text = ""
    pdf_reader = PdfReader(pdf_doc)
    for page in pdf_reader.pages:
        text += page.extract_text() 
    return text

def extracted_data(pages_data):
    template = """Extract all following values: Invoice Id, Description, Issue Date,
    Unit price, Amount, Bill For, from: {pages}. 
    Expected output: remove any dollar symbols {{'Invoice Id':'100139', 'Description': 'Unit Price",
    'Issue Date':'23/04/2025', 'Amount':'200', 'Bill For':'Siddhesh Jog', 'from':'Electricity Board"}}"""

    prompt_template = PromptTemplate(input_variables=["pages"], template=template)
    llm = ChatAnthropic(model="claude-sonnet-4-20250514",
                      temperature= 0.5,
                      max_tokens=2000,
                      max_retries=2)
    full_response = llm.invoke(prompt_template.format(pages=pages_data))
    return full_response

#create documents from uploaded pdfs
def create_docs(user_pdf_list):
    df = pd.DataFrame({
        'Invoice ID': pd.Series(dtype='int'),
        'Description': pd.Series(dtype='str'),
        'Issue Date': pd.Series(dtype='str'),
        'Unit Price': pd.Series(dtype='int'),
        'Amount': pd.Series(dtype='int'),
        'Bill For': pd.Series(dtype='str'),
        'from': pd.Series(dtype='str')
    })
    
    for filename in user_pdf_list:
        print(filename)
        raw_data = get_pdf_text(filename)
        llm_extracted_data = extracted_data(raw_data)
        print(llm_extracted_data)
        pattern = r'{(.+)}' #capture one or more characters except for the new line character
        match = re.search(pattern, llm_extracted_data.content, re.DOTALL)
        
        if match:
            extracted_text = match.group(1)
            data_dict = eval('{' + extracted_text + '}')
            print(data_dict)
        else:
            print("No match found.")
            
        df1 = pd.DataFrame([data_dict])
        df = pd.concat([df, df1], ignore_index=True)
        print("***************** Done ****************")
        df.head()
        return df