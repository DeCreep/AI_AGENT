import random
from datetime import datetime, timedelta


def check_balance(phone_number: str) -> dict:
    """بررسی موجودی"""
    balance = random.randint(5000, 500000)
    return {
        "status": "success",
        "phone_number": phone_number,
        "balance": balance,
        "balance_formatted": f"{balance:,} تومان",
        "expiry_date": "1404/06/31"
    }


def recharge_credit(phone_number: str, amount: int) -> dict:
    """شارژ اعتبار"""
    return {
        "status": "success",
        "message": f"{amount:,} تومان به {phone_number} شارژ شد",
        "new_balance": f"{random.randint(amount, amount * 2):,} تومان",
        "transaction_id": f"RCH-{random.randint(100000, 999999)}"
    }


def transfer_credit(
    from_number: str,
    to_number: str,
    amount: int
) -> dict:
    """انتقال اعتبار"""
    return {
        "status": "success",
        "message": f"{amount:,} تومان از {from_number} به {to_number} منتقل شد",
        "transaction_id": f"TRX-{random.randint(100000, 999999)}"
    }


def get_transaction_history(phone_number: str, days: int = 30) -> dict:
    """تاریخچه تراکنش‌ها"""
    transactions = []
    for i in range(5):
        transactions.append({
            "date": (datetime.now() - timedelta(days=random.randint(1, days))).strftime("%Y/%m/%d"),
            "type": random.choice(["شارژ", "کسر", "انتقال"]),
            "amount": f"{random.randint(5000, 100000):,} تومان",
            "balance_after": f"{random.randint(10000, 500000):,} تومان"
        })
    return {
        "status": "success",
        "phone_number": phone_number,
        "period_days": days,
        "transactions": transactions
    }


def get_bill_details(phone_number: str, month: str) -> dict:
    """جزئیات قبض"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "month": month,
        "total_amount": f"{random.randint(50000, 500000):,} تومان",
        "call_charges": f"{random.randint(20000, 200000):,} تومان",
        "internet_charges": f"{random.randint(10000, 100000):,} تومان",
        "sms_charges": f"{random.randint(1000, 10000):,} تومان",
        "due_date": "1403/09/30",
        "is_paid": random.choice([True, False])
    }


def pay_bill(phone_number: str, amount: int, payment_method: str) -> dict:
    """پرداخت قبض"""
    return {
        "status": "success",
        "message": f"قبض {phone_number} به مبلغ {amount:,} تومان پرداخت شد",
        "receipt_number": f"PAY-{random.randint(100000, 999999)}",
        "payment_date": datetime.now().strftime("%Y/%m/%d %H:%M")
    }


def get_credit_expiry(phone_number: str) -> dict:
    """استعلام تاریخ انقضای اعتبار"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "expiry_date": "1404/06/31",
        "days_remaining": random.randint(10, 365),
        "can_extend": True
    }


def extend_credit_validity(phone_number: str, days: int) -> dict:
    """تمدید اعتبار"""
    return {
        "status": "success",
        "message": f"اعتبار {phone_number} به مدت {days} روز تمدید شد",
        "new_expiry": "1404/12/29",
        "cost": f"{days * 100:,} تومان"
    }


def get_discount_offers(phone_number: str) -> dict:
    """پیشنهادهای تخفیف"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "offers": [
            {"title": "شارژ دوبل", "description": "شارژ بالای ۵۰ هزار تومان ۲۰٪ هدیه", "valid_until": "1403/09/30"},
            {"title": "بسته ویژه", "description": "بسته ۲۰ گیگ با ۳۰٪ تخفیف", "valid_until": "1403/09/15"},
        ]
    }


def setup_auto_recharge(
    phone_number: str,
    amount: int,
    threshold: int
) -> dict:
    """تنظیم شارژ خودکار"""
    return {
        "status": "success",
        "message": f"شارژ خودکار {phone_number} تنظیم شد",
        "auto_recharge_amount": f"{amount:,} تومان",
        "trigger_threshold": f"{threshold:,} تومان"
    }


def disable_auto_recharge(phone_number: str) -> dict:
    """غیرفعال‌سازی شارژ خودکار"""
    return {
        "status": "success",
        "message": f"شارژ خودکار {phone_number} غیرفعال شد"
    }


def get_postpaid_credit_limit(phone_number: str) -> dict:
    """استعلام سقف اعتبار خط دائمی"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "credit_limit": f"{random.randint(200000, 2000000):,} تومان",
        "current_usage": f"{random.randint(50000, 500000):,} تومان",
        "available_credit": f"{random.randint(100000, 1000000):,} تومان"
    }


def change_credit_limit(phone_number: str, new_limit: int) -> dict:
    """تغییر سقف اعتبار"""
    return {
        "status": "success",
        "message": f"سقف اعتبار {phone_number} به {new_limit:,} تومان تغییر یافت",
        "effective_date": datetime.now().strftime("%Y/%m/%d")
    }


def get_roaming_charges(phone_number: str, country: str) -> dict:
    """استعلام هزینه‌های رومینگ"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "country": country,
        "call_rate": f"{random.randint(5000, 20000):,} تومان دقیقه",
        "sms_rate": f"{random.randint(1000, 5000):,} تومان",
        "data_rate": f"{random.randint(10000, 50000):,} تومان مگابایت"
    }


def request_refund(
    phone_number: str,
    amount: int,
    reason: str
) -> dict:
    """درخواست استرداد وجه"""
    return {
        "status": "success",
        "message": f"درخواست استرداد {amount:,} تومان برای {phone_number} ثبت شد",
        "refund_id": f"REF-{random.randint(100000, 999999)}",
        "processing_days": "۳ تا ۵ روز کاری"
    }