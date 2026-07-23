import logging
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from agents.sim_agent import create_sim_agent
from agents.financial_agent import create_financial_agent
from agents.internet_agent import create_internet_agent
from config import GAPGPT_API_KEY, GAPGPT_BASE_URL, LLM_MODEL

logger = logging.getLogger(__name__)


class Supervisor:
    """
    Supervisor تصمیم می‌گیره کدام Agent باید درخواست را پردازش کند.
    
    سه Agent زیر نظرش کار می‌کنند:
    - SimAgent: خدمات سیم کارت
    - FinancialAgent: امور مالی
    - InternetAgent: اینترنت و داده
    """

    AGENTS = {
        "sim": "خدمات سیم کارت (پین، مسدودی، مالکیت، تعرفه، PUK، انتقال تماس)",
        "financial": "امور مالی (موجودی، شارژ، قبض، انتقال اعتبار، تخفیف، استرداد)",
        "internet": "اینترنت و داده (بسته اینترنت، مصرف، رومینگ، هات‌اسپات، سرعت، APN)",
    }

    def __init__(self):
        self.llm = ChatOpenAI(
            model=LLM_MODEL,
            openai_api_key=GAPGPT_API_KEY,
            openai_api_base=GAPGPT_BASE_URL,
            temperature=0,
        )

        self.agents = {
            "sim": create_sim_agent(),
            "financial": create_financial_agent(),
            "internet": create_internet_agent(),
        }

        self.prompt = ChatPromptTemplate.from_messages([
            (
                "system",
                """تو یک Supervisor هوشمند مرکز تماس همراه اول هستی.
                
وظیفه‌ات: تشخیص اینکه درخواست کاربر مربوط به کدام دپارتمان است.

دپارتمان‌ها:
- sim: {sim}
- financial: {financial}  
- internet: {internet}

فقط یکی از این سه کلمه را برگردان: sim یا financial یا internet
هیچ توضیح اضافه‌ای نده."""
            ),
            ("human", "درخواست کاربر: {query}"),
        ])

    def _route(self, query: str) -> str:
        """تشخیص می‌دهد کدام agent باید پاسخ دهد"""
        chain = self.prompt | self.llm
        result = chain.invoke({
            "query": query,
            "sim": self.AGENTS["sim"],
            "financial": self.AGENTS["financial"],
            "internet": self.AGENTS["internet"],
        })

        agent_name = result.content.strip().lower()

        # اطمینان از اینکه جواب معتبر است
        if agent_name not in self.agents:
            logger.warning(
                "agent نامعتبر: %s، پیش‌فرض sim", agent_name
            )
            agent_name = "sim"

        logger.info("درخواست به agent '%s' ارجاع شد", agent_name)
        return agent_name

    def process(
        self,
        query: str,
        chat_history: list = None
    ) -> dict:
        """
        درخواست را پردازش می‌کند.

        Returns:
            dict: {
                "response": پاسخ نهایی,
                "agent_used": نام agent استفاده شده,
            }
        """
        try:
            agent_name = self._route(query)
            agent = self.agents[agent_name]

            result = agent.invoke({
                "input": query,
                "chat_history": chat_history or [],
            })

            return {
                "response": result["output"],
                "agent_used": agent_name,
            }

        except Exception as e:
            logger.error("خطا در Supervisor: %s", e)
            return {
                "response": f"خطایی رخ داد: {str(e)}",
                "agent_used": None,
            }