import random
from datetime import datetime


def recover_pin_code(phone_number: str) -> dict:
    """بازیابی پین کد سیم کارت"""
    return {
        "status": "success",
        "message": f"پین کد جدید به {phone_number} پیامک شد",
        "ticket_id": f"TKT-{random.randint(10000, 99999)}"
    }


def get_sim_card_info(phone_number: str) -> dict:
    """اطلاعات کامل سیم کارت"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "owner_name": "علی محمدی",
        "national_id": "***5678",
        "sim_type": "4G",
        "sim_status": "فعال",
        "registration_date": "1398/03/15",
        "tariff_plan": "اعتباری"
    }


def block_sim_card(phone_number: str, reason: str = "گم شدن") -> dict:
    """مسدود کردن سیم کارت"""
    return {
        "status": "success",
        "message": f"سیم کارت {phone_number} به دلیل '{reason}' مسدود شد",
        "ticket_id": f"BLK-{random.randint(10000, 99999)}",
        "unblock_code": str(random.randint(100000, 999999))
    }


def unblock_sim_card(phone_number: str, unblock_code: str) -> dict:
    """رفع مسدودی سیم کارت"""
    return {
        "status": "success",
        "message": f"سیم کارت {phone_number} رفع مسدودی شد",
    }


def change_tariff_plan(phone_number: str, plan_name: str) -> dict:
    """تغییر طرح تعرفه"""
    return {
        "status": "success",
        "message": f"طرح {phone_number} به '{plan_name}' تغییر یافت",
        "effective_date": datetime.now().strftime("%Y/%m/%d")
    }


def get_sim_ownership(phone_number: str) -> dict:
    """استعلام مالکیت سیم کارت"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "owner_name": "علی محمدی",
        "national_id": "***5678",
        "ownership_date": "1398/03/15",
        "is_original_owner": True
    }


def transfer_sim_ownership(
    phone_number: str,
    new_owner_national_id: str,
    new_owner_name: str
) -> dict:
    """انتقال مالکیت سیم کارت"""
    return {
        "status": "success",
        "message": f"مالکیت {phone_number} به {new_owner_name} منتقل شد",
        "transfer_id": f"OWN-{random.randint(10000, 99999)}"
    }


def report_sim_lost(phone_number: str, national_id: str) -> dict:
    """گزارش گم شدن سیم کارت"""
    return {
        "status": "success",
        "message": f"سیم کارت {phone_number} مفقود اعلام شد",
        "report_id": f"LST-{random.randint(10000, 99999)}",
        "replacement_steps": "برای دریافت سیم کارت جدید به همراه کارت ملی به نمایندگی مراجعه کنید"
    }


def get_sim_replacement_info(phone_number: str) -> dict:
    """اطلاعات تعویض سیم کارت"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "can_replace": True,
        "replacement_fee": "50,000 تومان",
        "required_documents": ["کارت ملی", "حضور مالک"],
        "nearest_office": "شعبه ونک، خیابان ونک"
    }


def activate_sim_card(phone_number: str, activation_code: str) -> dict:
    """فعال‌سازی سیم کارت جدید"""
    return {
        "status": "success",
        "message": f"سیم کارت {phone_number} با موفقیت فعال شد",
        "activation_time": datetime.now().strftime("%Y/%m/%d %H:%M")
    }


def get_puk_code(phone_number: str, national_id: str) -> dict:
    """دریافت کد PUK"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "puk_code": str(random.randint(10000000, 99999999)),
        "warning": "بعد از ۱۰ بار اشتباه سیم کارت غیرقابل استفاده می‌شود"
    }


def change_phone_number(
    old_number: str,
    new_number: str,
    national_id: str
) -> dict:
    """تغییر شماره موبایل"""
    return {
        "status": "success",
        "message": f"شماره {old_number} به {new_number} تغییر یافت",
        "effective_date": datetime.now().strftime("%Y/%m/%d"),
        "ticket_id": f"CHN-{random.randint(10000, 99999)}"
    }


def get_sim_usage_stats(phone_number: str, month: str) -> dict:
    """آمار مصرف سیم کارت"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "month": month,
        "total_calls_minutes": random.randint(100, 1000),
        "total_sms_sent": random.randint(10, 200),
        "total_data_mb": random.randint(500, 10000),
        "total_cost": f"{random.randint(50000, 500000):,} تومان"
    }


def enable_call_forwarding(
    phone_number: str,
    forward_to: str,
    condition: str = "همیشه"
) -> dict:
    """فعال‌سازی انتقال تماس"""
    return {
        "status": "success",
        "message": f"انتقال تماس {phone_number} به {forward_to} فعال شد",
        "condition": condition
    }


def disable_call_forwarding(phone_number: str) -> dict:
    """غیرفعال‌سازی انتقال تماس"""
    return {
        "status": "success",
        "message": f"انتقال تماس {phone_number} غیرفعال شد"
    }