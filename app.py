import streamlit as st
from supervisor import Supervisor

st.set_page_config(
    page_title="سامانه هوشمند اپراتور",
    page_icon="📞",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Vazirmatn:wght@300;400;500;700&display=swap');

    * { font-family: 'Vazirmatn', sans-serif !important; }

    .stChatMessage, .stMarkdown, p, li, div {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stChatMessageContent"] {
        direction: rtl !important;
        font-size: 15px !important;
        line-height: 2 !important;
    }

    [data-testid="stChatInput"] textarea {
        direction: rtl !important;
        font-family: 'Vazirmatn', sans-serif !important;
        font-size: 15px !important;
    }

    [data-testid="stSidebar"] * {
        direction: rtl !important;
        text-align: right !important;
    }

    .agent-badge {
        display: inline-block;
        padding: 2px 10px;
        border-radius: 10px;
        font-size: 12px;
        font-weight: bold;
        margin-bottom: 8px;
    }

    .badge-sim { background-color: #1a472a; color: white; }
    .badge-financial { background-color: #1a3a6b; color: white; }
    .badge-internet { background-color: #4a1a6b; color: white; }
</style>
""", unsafe_allow_html=True)


if "supervisor" not in st.session_state:
    with st.spinner("در حال راه‌اندازی سیستم..."):
        st.session_state.supervisor = Supervisor()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

col1, col2 = st.columns([3, 1])
with col1:
    st.title("📞 سامانه هوشمند اپراتور همراه اول")
    st.caption("جایگزین هوشمند اپراتورهای مرکز تماس - پشتیبانی ۲۴ ساعته")


with st.sidebar:
    st.header("🤖 Agent های فعال")

    st.markdown("""
    <div style='background:#1a472a;color:white;padding:10px;border-radius:8px;margin-bottom:8px;'>
        🟢 <b>Agent سیم کارت</b><br>
        <small>پین، PUK، مسدودی، مالکیت، تعرفه</small>
    </div>
    <div style='background:#1a3a6b;color:white;padding:10px;border-radius:8px;margin-bottom:8px;'>
        🔵 <b>Agent مالی</b><br>
        <small>موجودی، شارژ، قبض، انتقال اعتبار</small>
    </div>
    <div style='background:#4a1a6b;color:white;padding:10px;border-radius:8px;margin-bottom:8px;'>
        🟣 <b>Agent اینترنت</b><br>
        <small>بسته اینترنت، مصرف، رومینگ، هات‌اسپات</small>
    </div>
    """, unsafe_allow_html=True)

    st.divider()
    st.header("💡 نمونه درخواست‌ها")
    st.markdown("""
    **سیم کارت:**
    - پین کد 09121234567 رو بازیابی کن
    - سیم کارتم رو مسدود کن، گم شده
    - کد PUK شماره 09121234567 رو بده

    **مالی:**
    - موجودی 09121234567 چقدره؟
    - ۵۰ هزار تومان به 09351234567 منتقل کن
    - تخفیف‌های موجود برام نشون بده

    **اینترنت:**
    - چقدر اینترنت دارم؟
    - بسته ۲۰ گیگ رو فعال کن
    - سرعت اینترنتم رو تست کن
    - پوشش ۵G تهران چطوره؟
    """)

    st.divider()

    if st.button("🗑️ پاک کردن مکالمه", use_container_width=True):
        st.session_state.messages = []
        st.session_state.chat_history = []
        st.rerun()

AGENT_LABELS = {
    "sim": ("🟢 Agent سیم کارت", "badge-sim"),
    "financial": ("🔵 Agent مالی", "badge-financial"),
    "internet": ("🟣 Agent اینترنت", "badge-internet"),
}

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        if msg["role"] == "assistant" and msg.get("agent"):
            label, css = AGENT_LABELS.get(
                msg["agent"], ("🤖 Agent", "badge-sim")
            )
            st.markdown(
                f'<div class="agent-badge {css}">{label}</div>',
                unsafe_allow_html=True
            )
        st.markdown(msg["content"])


if prompt := st.chat_input("درخواست خود را بنویسید..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("در حال پردازش..."):
            result = st.session_state.supervisor.process(
                query=prompt,
                chat_history=st.session_state.chat_history,
            )

        agent_name = result.get("agent_used")
        if agent_name:
            label, css = AGENT_LABELS.get(agent_name, ("🤖", "badge-sim"))
            st.markdown(
                f'<div class="agent-badge {css}">{label}</div>',
                unsafe_allow_html=True
            )

        st.markdown(result["response"])

    st.session_state.messages.append({
        "role": "assistant",
        "content": result["response"],
        "agent": agent_name,
    })

    from langchain_core.messages import HumanMessage, AIMessage
    st.session_state.chat_history.extend([
        HumanMessage(content=prompt),
        AIMessage(content=result["response"]),
    ])