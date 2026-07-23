import json
from langchain.tools import tool
from fake_apis.financial_apis import (
    check_balance,
    recharge_credit,
    transfer_credit,
    get_transaction_history,
    get_bill_details,
    pay_bill,
    get_credit_expiry,
    extend_credit_validity,
    get_discount_offers,
    setup_auto_recharge,
    disable_auto_recharge,
    get_postpaid_credit_limit,
    change_credit_limit,
    get_roaming_charges,
    request_refund,
)


@tool
def tool_check_balance(phone_number: str) -> str:
    """
    بررسی موجودی و اعتبار سیم کارت.
    وقتی مشتری می‌خواهد موجودی فعلی خود را بداند.
    ورودی: شماره موبایل
    """
    result = check_balance(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_recharge_credit(phone_number: str, amount: int) -> str:
    """
    شارژ اعتبار سیم کارت.
    وقتی مشتری می‌خواهد اعتبار خود را افزایش دهد.
    ورودی: شماره موبایل و مبلغ شارژ به تومان
    """
    result = recharge_credit(phone_number, amount)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_transfer_credit(
    from_number: str,
    to_number: str,
    amount: int
) -> str:
    """
    انتقال اعتبار از یک شماره به شماره دیگر.
    وقتی مشتری می‌خواهد اعتبار خود را به شماره دیگری منتقل کند.
    ورودی: شماره مبدا، شماره مقصد، مبلغ به تومان
    """
    result = transfer_credit(from_number, to_number, amount)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_transaction_history(phone_number: str, days: int) -> str:
    """
    تاریخچه تراکنش‌های مالی سیم کارت.
    وقتی مشتری می‌خواهد سابقه شارژ و کسر اعتبار خود را ببیند.
    ورودی: شماره موبایل و تعداد روزهای گذشته
    """
    result = get_transaction_history(phone_number, days)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_bill_details(phone_number: str, month: str) -> str:
    """
    جزئیات قبض ماهانه.
    وقتی مشتری می‌خواهد جزئیات قبض یک ماه خاص را ببیند.
    ورودی: شماره موبایل و ماه مورد نظر مثل 1403/08
    """
    result = get_bill_details(phone_number, month)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_pay_bill(
    phone_number: str,
    amount: int,
    payment_method: str
) -> str:
    """
    پرداخت قبض تلفن همراه.
    وقتی مشتری می‌خواهد قبض خود را پرداخت کند.
    ورودی: شماره موبایل، مبلغ، روش پرداخت مثل کارت بانکی
    """
    result = pay_bill(phone_number, amount, payment_method)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_credit_expiry(phone_number: str) -> str:
    """
    استعلام تاریخ انقضای اعتبار سیم کارت.
    وقتی مشتری می‌خواهد بداند اعتبارش تا چه تاریخی معتبر است.
    ورودی: شماره موبایل
    """
    result = get_credit_expiry(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_extend_credit_validity(phone_number: str, days: int) -> str:
    """
    تمدید اعتبار سیم کارت.
    وقتی مشتری می‌خواهد مدت اعتبار سیم کارتش را تمدید کند.
    ورودی: شماره موبایل و تعداد روزهای تمدید
    """
    result = extend_credit_validity(phone_number, days)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_discount_offers(phone_number: str) -> str:
    """
    مشاهده پیشنهادهای تخفیف و جوایز ویژه.
    وقتی مشتری می‌خواهد تخفیف‌ها و پیشنهادهای ویژه خود را ببیند.
    ورودی: شماره موبایل
    """
    result = get_discount_offers(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_setup_auto_recharge(
    phone_number: str,
    amount: int,
    threshold: int
) -> str:
    """
    تنظیم شارژ خودکار سیم کارت.
    وقتی مشتری می‌خواهد وقتی موجودی به حد مشخصی رسید خودکار شارژ شود.
    ورودی: شماره موبایل، مبلغ شارژ خودکار، حد آستانه برای فعال شدن
    """
    result = setup_auto_recharge(phone_number, amount, threshold)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_disable_auto_recharge(phone_number: str) -> str:
    """
    غیرفعال‌سازی شارژ خودکار.
    وقتی مشتری می‌خواهد شارژ خودکار را خاموش کند.
    ورودی: شماره موبایل
    """
    result = disable_auto_recharge(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_postpaid_credit_limit(phone_number: str) -> str:
    """
    استعلام سقف اعتبار خط دائمی.
    وقتی مشتری خط دائمی دارد و می‌خواهد سقف اعتبار خود را بداند.
    ورودی: شماره موبایل
    """
    result = get_postpaid_credit_limit(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_change_credit_limit(phone_number: str, new_limit: int) -> str:
    """
    تغییر سقف اعتبار خط دائمی.
    وقتی مشتری می‌خواهد سقف اعتبار ماهانه خود را تغییر دهد.
    ورودی: شماره موبایل و سقف جدید به تومان
    """
    result = change_credit_limit(phone_number, new_limit)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_roaming_charges(phone_number: str, country: str) -> str:
    """
    استعلام هزینه‌های رومینگ در کشور مشخص.
    وقتی مشتری می‌خواهد بداند در کشور خارجی چقدر هزینه دارد.
    ورودی: شماره موبایل و نام کشور
    """
    result = get_roaming_charges(phone_number, country)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_request_refund(
    phone_number: str,
    amount: int,
    reason: str
) -> str:
    """
    درخواست استرداد وجه.
    وقتی مشتری به اشتباه شارژ شده یا می‌خواهد مبلغی را پس بگیرد.
    ورودی: شماره موبایل، مبلغ، دلیل استرداد
    """
    result = request_refund(phone_number, amount, reason)
    return json.dumps(result, ensure_ascii=False)


def get_financial_tools():
    return [
        tool_check_balance,
        tool_recharge_credit,
        tool_transfer_credit,
        tool_get_transaction_history,
        tool_get_bill_details,
        tool_pay_bill,
        tool_get_credit_expiry,
        tool_extend_credit_validity,
        tool_get_discount_offers,
        tool_setup_auto_recharge,
        tool_disable_auto_recharge,
        tool_get_postpaid_credit_limit,
        tool_change_credit_limit,
        tool_get_roaming_charges,
        tool_request_refund,
    ]