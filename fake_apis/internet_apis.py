import random
from datetime import datetime, timedelta


def get_internet_packages(phone_number: str) -> dict:
    """لیست بسته‌های اینترنت"""
    return {
        "status": "success",
        "current_package": "بسته ۱۰ گیگ ماهانه",
        "remaining_data": "۳.۵ گیگابایت",
        "packages": [
            {"name": "بسته ۱ گیگ", "price": "5,000 تومان", "validity": "۷ روز"},
            {"name": "بسته ۵ گیگ", "price": "20,000 تومان", "validity": "۳۰ روز"},
            {"name": "بسته ۱۰ گیگ", "price": "35,000 تومان", "validity": "۳۰ روز"},
            {"name": "بسته ۲۰ گیگ", "price": "60,000 تومان", "validity": "۳۰ روز"},
            {"name": "بسته نامحدود شب", "price": "15,000 تومان", "validity": "۳۰ روز"},
            {"name": "بسته ۵۰ گیگ", "price": "120,000 تومان", "validity": "۳۰ روز"},
            {"name": "بسته ۱۰۰ گیگ", "price": "200,000 تومان", "validity": "۳۰ روز"},
        ]
    }


def activate_internet_package(phone_number: str, package_name: str) -> dict:
    """فعال‌سازی بسته اینترنت"""
    return {
        "status": "success",
        "message": f"بسته '{package_name}' برای {phone_number} فعال شد",
        "activation_code": f"ACT-{random.randint(1000, 9999)}",
        "expiry_date": (datetime.now() + timedelta(days=30)).strftime("%Y/%m/%d")
    }


def deactivate_internet_package(phone_number: str) -> dict:
    """غیرفعال‌سازی بسته اینترنت"""
    return {
        "status": "success",
        "message": f"بسته اینترنت فعال {phone_number} غیرفعال شد"
    }


def get_remaining_data(phone_number: str) -> dict:
    """استعلام اینترنت باقی‌مانده"""
    remaining = round(random.uniform(0.1, 20.0), 2)
    return {
        "status": "success",
        "phone_number": phone_number,
        "remaining_data": f"{remaining} گیگابایت",
        "package_name": "بسته ۲۰ گیگ ماهانه",
        "expiry_date": (datetime.now() + timedelta(days=random.randint(1, 30))).strftime("%Y/%m/%d")
    }


def get_internet_usage_history(phone_number: str, days: int = 7) -> dict:
    """تاریخچه مصرف اینترنت"""
    history = []
    for i in range(days):
        date = (datetime.now() - timedelta(days=i)).strftime("%Y/%m/%d")
        history.append({
            "date": date,
            "usage_mb": random.randint(50, 2000),
        })
    return {
        "status": "success",
        "phone_number": phone_number,
        "history": history,
        "total_usage_mb": sum(h["usage_mb"] for h in history)
    }


def enable_data_roaming(phone_number: str, country: str) -> dict:
    """فعال‌سازی اینترنت رومینگ"""
    return {
        "status": "success",
        "message": f"اینترنت رومینگ {phone_number} در {country} فعال شد",
        "daily_limit": "۱۰۰ مگابایت",
        "rate": "۵۰,۰۰۰ تومان روزانه"
    }


def disable_data_roaming(phone_number: str) -> dict:
    """غیرفعال‌سازی اینترنت رومینگ"""
    return {
        "status": "success",
        "message": f"اینترنت رومینگ {phone_number} غیرفعال شد"
    }


def get_speed_test_result(phone_number: str) -> dict:
    """تست سرعت اینترنت"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "download_speed": f"{random.randint(10, 100)} Mbps",
        "upload_speed": f"{random.randint(5, 50)} Mbps",
        "latency": f"{random.randint(20, 100)} ms",
        "network_type": random.choice(["4G", "4G+", "5G"])
    }


def enable_wifi_calling(phone_number: str) -> dict:
    """فعال‌سازی تماس از طریق WiFi"""
    return {
        "status": "success",
        "message": f"WiFi Calling برای {phone_number} فعال شد"
    }


def disable_wifi_calling(phone_number: str) -> dict:
    """غیرفعال‌سازی تماس از طریق WiFi"""
    return {
        "status": "success",
        "message": f"WiFi Calling برای {phone_number} غیرفعال شد"
    }


def get_apn_settings(phone_number: str) -> dict:
    """دریافت تنظیمات APN"""
    return {
        "status": "success",
        "phone_number": phone_number,
        "apn": "mtnirancell",
        "username": "",
        "password": "",
        "mcc": "432",
        "mnc": "35"
    }


def reset_apn_settings(phone_number: str) -> dict:
    """بازنشانی تنظیمات APN"""
    return {
        "status": "success",
        "message": f"تنظیمات APN {phone_number} بازنشانی شد",
        "sms_sent": True
    }


def get_5g_coverage(location: str) -> dict:
    """استعلام پوشش ۵G"""
    return {
        "status": "success",
        "location": location,
        "has_5g_coverage": random.choice([True, False]),
        "coverage_quality": random.choice(["عالی", "خوب", "متوسط"]),
        "nearest_5g_tower": f"برج {random.randint(1, 100)} - {location}"
    }


def enable_hotspot(phone_number: str, hotspot_name: str) -> dict:
    """فعال‌سازی هات‌اسپات"""
    return {
        "status": "success",
        "message": f"هات‌اسپات '{hotspot_name}' برای {phone_number} فعال شد",
        "password": f"pass{random.randint(1000, 9999)}"
    }


def disable_hotspot(phone_number: str) -> dict:
    """غیرفعال‌سازی هات‌اسپات"""
    return {
        "status": "success",
        "message": f"هات‌اسپات {phone_number} غیرفعال شد"
    }


def get_network_congestion_status(area_code: str) -> dict:
    """وضعیت ترافیک شبکه"""
    return {
        "status": "success",
        "area_code": area_code,
        "congestion_level": random.choice(["کم", "متوسط", "زیاد"]),
        "estimated_speed": f"{random.randint(5, 50)} Mbps",
        "peak_hours": "۱۸ تا ۲۳"
    }


def subscribe_unlimited_night(phone_number: str) -> dict:
    """اشتراک اینترنت نامحدود شبانه"""
    return {
        "status": "success",
        "message": f"اینترنت نامحدود شبانه برای {phone_number} فعال شد",
        "active_hours": "۰۰:۰۰ تا ۰۷:۰۰",
        "monthly_fee": "۱۵,۰۰۰ تومان"
    }


def unsubscribe_unlimited_night(phone_number: str) -> dict:
    """لغو اشتراک اینترنت نامحدود شبانه"""
    return {
        "status": "success",
        "message": f"اینترنت نامحدود شبانه {phone_number} لغو شد"
    }


def get_data_gift(phone_number: str) -> dict:
    """دریافت هدیه اینترنت"""
    gift = random.randint(100, 2000)
    return {
        "status": "success",
        "phone_number": phone_number,
        "gift_data_mb": gift,
        "message": f"{gift} مگابایت اینترنت هدیه به {phone_number} اضافه شد",
        "expiry": (datetime.now() + timedelta(days=7)).strftime("%Y/%m/%d")
    }


def share_data(
    from_number: str,
    to_number: str,
    amount_mb: int
) -> dict:
    """اشتراک‌گذاری اینترنت"""
    return {
        "status": "success",
        "message": f"{amount_mb} مگابایت از {from_number} به {to_number} منتقل شد",
        "transfer_id": f"DAT-{random.randint(100000, 999999)}"
    }