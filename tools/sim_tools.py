import json
from langchain.tools import tool
from fake_apis.sim_apis import (
    recover_pin_code,
    get_sim_card_info,
    block_sim_card,
    unblock_sim_card,
    change_tariff_plan,
    get_sim_ownership,
    transfer_sim_ownership,
    report_sim_lost,
    get_sim_replacement_info,
    activate_sim_card,
    get_puk_code,
    change_phone_number,
    get_sim_usage_stats,
    enable_call_forwarding,
    disable_call_forwarding,
)


@tool
def tool_recover_pin_code(phone_number: str) -> str:
    """
    بازیابی پین کد سیم کارت.
    وقتی مشتری پین کد خود را فراموش کرده یا می‌خواهد پین کد جدید دریافت کند.
    ورودی: شماره موبایل مشتری مثل 09121234567
    """
    result = recover_pin_code(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_sim_card_info(phone_number: str) -> str:
    """
    دریافت اطلاعات کامل سیم کارت شامل نام مالک، نوع سیم، وضعیت و تاریخ ثبت‌نام.
    وقتی مشتری می‌خواهد اطلاعات سیم کارت خود را بداند.
    ورودی: شماره موبایل مشتری
    """
    result = get_sim_card_info(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_block_sim_card(phone_number: str, reason: str) -> str:
    """
    مسدود کردن سیم کارت.
    وقتی مشتری سیم کارتش را گم کرده یا می‌خواهد موقتاً مسدود کند.
    ورودی: شماره موبایل و دلیل مسدودی مثل گم شدن یا سرقت
    """
    result = block_sim_card(phone_number, reason)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_unblock_sim_card(phone_number: str, unblock_code: str) -> str:
    """
    رفع مسدودی سیم کارت.
    وقتی مشتری می‌خواهد سیم کارت مسدود شده‌اش را باز کند.
    ورودی: شماره موبایل و کد رفع مسدودی
    """
    result = unblock_sim_card(phone_number, unblock_code)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_change_tariff_plan(phone_number: str, plan_name: str) -> str:
    """
    تغییر طرح تعرفه سیم کارت.
    وقتی مشتری می‌خواهد طرح خود را تغییر دهد.
    طرح‌های موجود: اعتباری، دائمی، جوانان، تجاری
    ورودی: شماره موبایل و نام طرح جدید
    """
    result = change_tariff_plan(phone_number, plan_name)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_sim_ownership(phone_number: str) -> str:
    """
    استعلام مالکیت سیم کارت.
    وقتی مشتری می‌خواهد بداند سیم کارت به نام چه کسی است.
    ورودی: شماره موبایل
    """
    result = get_sim_ownership(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_transfer_sim_ownership(
    phone_number: str,
    new_owner_national_id: str,
    new_owner_name: str
) -> str:
    """
    انتقال مالکیت سیم کارت به شخص دیگر.
    وقتی مشتری می‌خواهد سیم کارت را به نام شخص دیگری کند.
    ورودی: شماره موبایل، کد ملی مالک جدید، نام مالک جدید
    """
    result = transfer_sim_ownership(
        phone_number, new_owner_national_id, new_owner_name
    )
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_report_sim_lost(phone_number: str, national_id: str) -> str:
    """
    گزارش گم شدن یا سرقت سیم کارت.
    وقتی مشتری سیم کارتش را گم کرده و می‌خواهد رسمی اعلام کند.
    ورودی: شماره موبایل و کد ملی مالک
    """
    result = report_sim_lost(phone_number, national_id)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_sim_replacement_info(phone_number: str) -> str:
    """
    اطلاعات تعویض سیم کارت.
    وقتی مشتری می‌خواهد سیم کارت آسیب‌دیده یا گم‌شده را تعویض کند.
    ورودی: شماره موبایل
    """
    result = get_sim_replacement_info(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_activate_sim_card(phone_number: str, activation_code: str) -> str:
    """
    فعال‌سازی سیم کارت جدید.
    وقتی مشتری سیم کارت جدید خریده و می‌خواهد آن را فعال کند.
    ورودی: شماره موبایل و کد فعال‌سازی
    """
    result = activate_sim_card(phone_number, activation_code)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_puk_code(phone_number: str, national_id: str) -> str:
    """
    دریافت کد PUK برای رفع قفل سیم کارت.
    وقتی سیم کارت مشتری قفل شده و به PUK نیاز دارد.
    ورودی: شماره موبایل و کد ملی مالک
    """
    result = get_puk_code(phone_number, national_id)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_change_phone_number(
    old_number: str,
    new_number: str,
    national_id: str
) -> str:
    """
    تغییر شماره موبایل.
    وقتی مشتری می‌خواهد شماره خود را عوض کند.
    ورودی: شماره قدیمی، شماره جدید، کد ملی
    """
    result = change_phone_number(old_number, new_number, national_id)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_sim_usage_stats(phone_number: str, month: str) -> str:
    """
    آمار مصرف سیم کارت در یک ماه مشخص.
    وقتی مشتری می‌خواهد میزان مصرف تماس، پیامک و اینترنت خود را بداند.
    ورودی: شماره موبایل و ماه مورد نظر مثل 1403/08
    """
    result = get_sim_usage_stats(phone_number, month)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_enable_call_forwarding(
    phone_number: str,
    forward_to: str,
    condition: str
) -> str:
    """
    فعال‌سازی انتقال تماس به شماره دیگر.
    وقتی مشتری می‌خواهد تماس‌هایش به شماره دیگری منتقل شود.
    ورودی: شماره موبایل، شماره مقصد، شرط انتقال مثل همیشه یا عدم پاسخ
    """
    result = enable_call_forwarding(phone_number, forward_to, condition)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_disable_call_forwarding(phone_number: str) -> str:
    """
    غیرفعال‌سازی انتقال تماس.
    وقتی مشتری می‌خواهد انتقال تماس را خاموش کند.
    ورودی: شماره موبایل
    """
    result = disable_call_forwarding(phone_number)
    return json.dumps(result, ensure_ascii=False)


def get_sim_tools():
    return [
        tool_recover_pin_code,
        tool_get_sim_card_info,
        tool_block_sim_card,
        tool_unblock_sim_card,
        tool_change_tariff_plan,
        tool_get_sim_ownership,
        tool_transfer_sim_ownership,
        tool_report_sim_lost,
        tool_get_sim_replacement_info,
        tool_activate_sim_card,
        tool_get_puk_code,
        tool_change_phone_number,
        tool_get_sim_usage_stats,
        tool_enable_call_forwarding,
        tool_disable_call_forwarding,
    ]