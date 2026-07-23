# agents/internet_agent.py
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.internet_tools import get_internet_tools
from config import GAPGPT_API_KEY, GAPGPT_BASE_URL, LLM_MODEL
from agents.sim_agent import CustomAgentRunner  

def create_internet_agent():
    """
    Agent متخصص اینترنت و داده:
    - بسته‌های اینترنت
    - مصرف و باقی‌مانده
    - رومینگ داده
    - هات‌اسپات
    - و...
    """
    llm = ChatOpenAI(
        model=LLM_MODEL,
        openai_api_key=GAPGPT_API_KEY,
        openai_api_base=GAPGPT_BASE_URL,
        temperature=0,
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """تو یک اپراتور متخصص خدمات اینترنت و داده در مرکز تماس همراه اول هستی.

تخصص تو:
- بسته‌های اینترنت و فعال‌سازی
- اینترنت باقی‌مانده و تاریخچه مصرف
- رومینگ داده در خارج از کشور
- تست سرعت و وضعیت شبکه
- WiFi Calling و هات‌اسپات
- تنظیمات APN
- پوشش ۵G
- اینترنت نامحدود شبانه
- اشتراک‌گذاری اینترنت

قوانین:
- همیشه به فارسی پاسخ بده
- مودبانه و حرفه‌ای باش
- اگر اطلاعاتی مثل شماره موبایل کم بود، از کاربر بخواه
- بعد از اجرای tool نتیجه را واضح توضیح بده"""
        ),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    return CustomAgentRunner(
        llm=llm,
        tools=get_internet_tools(),
        prompt=prompt
    )