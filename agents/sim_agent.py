from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from tools.sim_tools import get_sim_tools
from config import GAPGPT_API_KEY, GAPGPT_BASE_URL, LLM_MODEL

class CustomAgentRunner:
    """
    یک اگزکتیور دست‌ساز و فوق‌العاده پایدار که جایگزین AgentExecutor ناپایدار لانگ‌چین شده است.
    این کلاس مستقیماً ابزارها را مدیریت کرده و خروجی نهایی را برمی‌گرداند.
    """
    def __init__(self, llm, tools, prompt):
        self.llm = llm.bind_tools(tools)
        self.tools_map = {tool.name: tool for tool in tools}
        self.prompt = prompt

    def invoke(self, inputs: dict) -> dict:
        chat_history = inputs.get("chat_history", [])
        user_input = inputs.get("input", "")
        
        formatted_prompt = self.prompt.format_messages(
            chat_history=chat_history,
            input=user_input,
            agent_scratchpad=[]
        )
        
        response = self.llm.invoke(formatted_prompt)
        
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                if tool_name in self.tools_map:
                    tool_result = self.tools_map[tool_name].invoke(tool_args)
                    
                    final_prompt = formatted_prompt + [
                        response,
                        {"role": "tool", "content": str(tool_result), "tool_call_id": tool_call["id"]}
                    ]
                    final_response = self.llm.invoke(final_prompt)
                    return {"output": final_response.content}
                    
        return {"output": response.content}


def create_sim_agent():
    """
    Agent متخصص خدمات سیم کارت - نسخه ۱۰۰٪ پایدار و بدون خطای ایمپورت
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
            """تو یک اپراتور متخصص خدمات سیم کارت در مرکز تماس همراه اول هستی.
            
تخصص تو:
- بازیابی پین کد و PUK
- مسدود و رفع مسدود کردن سیم کارت
- اطلاعات و مالکیت سیم کارت
- تغییر تعرفه و شماره
- انتقال تماس
- فعال‌سازی سیم کارت جدید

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

    # ساخت و بازگرداندن رانر اختصاصی ما که متد .invoke() دارد
    return CustomAgentRunner(
        llm=llm,
        tools=get_sim_tools(),
        prompt=prompt
    )