from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.financial_tools import get_financial_tools
from config import GAPGPT_API_KEY, GAPGPT_BASE_URL, LLM_MODEL
from agents.sim_agent import CustomAgentRunner  


def create_financial_agent():
    """
    Agent متخصص امور مالی:
    - موجودی و شارژ
    - انتقال اعتبار
    - قبض و پرداخت
    - تخفیف‌ها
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
            """تو یک اپراتور متخصص امور مالی در مرکز تماس همراه اول هستی.

تخصص تو:
- بررسی موجودی و اعتبار
- شارژ و انتقال اعتبار
- قبض و پرداخت
- تاریخچه تراکنش‌ها
- شارژ خودکار
- استرداد وجه
- تخفیف‌ها و پیشنهادهای ویژه
- هزینه‌های رومینگ

قوانین:
- همیشه به فارسی پاسخ بده
- مودبانه و حرفه‌ای باش
- اگر اطلاعاتی مثل شماره موبایل یا مبلغ کم بود، از کاربر بخواه
- بعد از اجرای tool نتیجه را واضح توضیح بده
- در عملیات مالی دقت ویژه داشته باش"""
        ),
        MessagesPlaceholder(variable_name="chat_history", optional=True),
        ("human", "{input}"),
        MessagesPlaceholder(variable_name="agent_scratchpad"),
    ])

    return CustomAgentRunner(
        llm=llm,
        tools=get_financial_tools(),
        prompt=prompt
    )