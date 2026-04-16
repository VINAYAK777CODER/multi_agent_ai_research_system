from langgraph.prebuilt import create_react_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import search_web, scrape_url
from dotenv import load_dotenv
import os

load_dotenv()

# ==============================
# LLM Initialization (SAFE)
# ==============================
try:
    tool_llm = ChatGroq(
        model="llama-3.3-70b-versatile",   # ✅ NOT deprecated, free on Groq
        temperature=0                       # ✅ temperature=0 fixes tool-calling
    )
except Exception as e:
    print("❌ Error initializing tool LLM:", str(e))
    tool_llm = None

try:
    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.7
    )
except Exception as e:
    print("❌ Error initializing LLM:", str(e))
    llm = None


# ==============================
# First Agent
# ==============================
def build_search_agent():
    try:
        return create_react_agent(
            tool_llm,           # ← temperature=0 for reliable tool calls
            tools=[search_web]
        )
    except Exception as e:
        print("❌ Error building search agent:", str(e))
        return None


# ==============================
# Second Agent
# ==============================
def build_reader_agent():
    try:
        return create_react_agent(
            tool_llm,           # ← temperature=0 for reliable tool calls
            tools=[scrape_url]
        )
    except Exception as e:
        print("❌ Error building reader agent:", str(e))
        return None


# ==============================
# Writer Chain
# ==============================
try:
    writer_prompt = ChatPromptTemplate.from_messages([
        ("system", """You are an expert research writer.

Your job is to create clear, structured, and insightful reports based on given research.
Always use factual information and avoid assumptions.
"""),

        ("human", """Write a detailed research report on the topic below.

Topic:
{topic}

Research Data:
{research}

Instructions:
- Use only the provided research data
- Write in a professional and structured format
- Ensure clarity and depth

Structure:
- Introduction
- Key Findings (minimum 3 detailed points)
- Conclusion
- Sources (mention any URLs if present)

Keep the report detailed, factual, and well-organized.
""")
    ])

    writer_chain = writer_prompt | llm | StrOutputParser()

except Exception as e:
    print("❌ Error creating writer chain:", str(e))
    writer_chain = None


# ==============================
# Critic Chain
# ==============================
try:
    critic_prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a sharp and constructive research critic. Be honest, specific, and objective."),
        
        ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- Point 1
- Point 2

Areas to Improve:
- Point 1
- Point 2

One line verdict:
Your final judgment here.
""")
    ])

    critic_chain = critic_prompt | llm | StrOutputParser()

except Exception as e:
    print("❌ Error creating critic chain:", str(e))
    critic_chain = None