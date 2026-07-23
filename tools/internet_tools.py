import json
from langchain.tools import tool
from fake_apis.internet_apis import (
    get_internet_packages,
    activate_internet_package,
    deactivate_internet_package,
    get_remaining_data,
    get_internet_usage_history,
    enable_data_roaming,
    disable_data_roaming,
    get_speed_test_result,
    enable_wifi_calling,
    disable_wifi_calling,
    get_apn_settings,
    reset_apn_settings,
    get_5g_coverage,
    enable_hotspot,
    disable_hotspot,
    get_network_congestion_status,
    subscribe_unlimited_night,
    unsubscribe_unlimited_night,
    get_data_gift,
    share_data,
)


@tool
def tool_get_internet_packages(phone_number: str) -> str:
    """
    دریافت لیست بسته‌های اینترنت موجود و بسته فعلی مشتری.
    وقتی مشتری می‌خواهد بسته‌های اینترنت را ببیند.
    ورودی: شماره موبایل
    """
    result = get_internet_packages(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_activate_internet_package(phone_number: str, package_name: str) -> str:
    """
    فعال‌سازی بسته اینترنت.
    وقتی مشتری می‌خواهد یک بسته اینترنت مشخص را فعال کند.
    ورودی: شماره موبایل و نام بسته مثل بسته ۱۰ گیگ
    """
    result = activate_internet_package(phone_number, package_name)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_deactivate_internet_package(phone_number: str) -> str:
    """
    غیرفعال‌سازی بسته اینترنت فعلی.
    وقتی مشتری می‌خواهد بسته اینترنت فعلی‌اش را لغو کند.
    ورودی: شماره موبایل
    """
    result = deactivate_internet_package(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_remaining_data(phone_number: str) -> str:
    """
    استعلام اینترنت باقی‌مانده.
    وقتی مشتری می‌خواهد بداند چقدر اینترنت برایش مانده.
    ورودی: شماره موبایل
    """
    result = get_remaining_data(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_internet_usage_history(phone_number: str, days: int) -> str:
    """
    تاریخچه مصرف اینترنت.
    وقتی مشتری می‌خواهد ببیند چقدر اینترنت مصرف کرده.
    ورودی: شماره موبایل و تعداد روز
    """
    result = get_internet_usage_history(phone_number, days)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_enable_data_roaming(phone_number: str, country: str) -> str:
    """
    فعال‌سازی اینترنت رومینگ در کشور خارجی.
    وقتی مشتری می‌خواهد در سفر خارجی از اینترنت استفاده کند.
    ورودی: شماره موبایل و نام کشور
    """
    result = enable_data_roaming(phone_number, country)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_disable_data_roaming(phone_number: str) -> str:
    """
    غیرفعال‌سازی اینترنت رومینگ.
    ورودی: شماره موبایل
    """
    result = disable_data_roaming(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_speed_test_result(phone_number: str) -> str:
    """
    تست سرعت اینترنت مشتری.
    وقتی مشتری از کندی اینترنت شکایت دارد یا می‌خواهد سرعت را بداند.
    ورودی: شماره موبایل
    """
    result = get_speed_test_result(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_enable_wifi_calling(phone_number: str) -> str:
    """
    فعال‌سازی تماس از طریق WiFi.
    وقتی مشتری می‌خواهد از طریق اینترنت تماس برقرار کند.
    ورودی: شماره موبایل
    """
    result = enable_wifi_calling(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_disable_wifi_calling(phone_number: str) -> str:
    """
    غیرفعال‌سازی تماس از طریق WiFi.
    ورودی: شماره موبایل
    """
    result = disable_wifi_calling(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_apn_settings(phone_number: str) -> str:
    """
    دریافت تنظیمات APN اینترنت.
    وقتی مشتری مشکل اتصال اینترنت دارد و به تنظیمات نیاز دارد.
    ورودی: شماره موبایل
    """
    result = get_apn_settings(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_reset_apn_settings(phone_number: str) -> str:
    """
    بازنشانی تنظیمات APN به حالت پیش‌فرض.
    وقتی مشتری تنظیمات اینترنت را خراب کرده و اینترنت کار نمی‌کند.
    ورودی: شماره موبایل
    """
    result = reset_apn_settings(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_5g_coverage(location: str) -> str:
    """
    استعلام پوشش شبکه ۵G در یک منطقه.
    وقتی مشتری می‌خواهد بداند آیا منطقه‌اش پوشش ۵G دارد.
    ورودی: نام منطقه یا شهر
    """
    result = get_5g_coverage(location)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_enable_hotspot(phone_number: str, hotspot_name: str) -> str:
    """
    فعال‌سازی هات‌اسپات موبایل.
    وقتی مشتری می‌خواهد اینترنت موبایلش را با دیگران به اشتراک بگذارد.
    ورودی: شماره موبایل و نام هات‌اسپات
    """
    result = enable_hotspot(phone_number, hotspot_name)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_disable_hotspot(phone_number: str) -> str:
    """
    غیرفعال‌سازی هات‌اسپات موبایل.
    ورودی: شماره موبایل
    """
    result = disable_hotspot(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_network_congestion_status(area_code: str) -> str:
    """
    بررسی وضعیت ترافیک و شلوغی شبکه در یک منطقه.
    وقتی مشتری از کندی اینترنت در منطقه‌اش شکایت دارد.
    ورودی: کد منطقه یا نام شهر
    """
    result = get_network_congestion_status(area_code)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_subscribe_unlimited_night(phone_number: str) -> str:
    """
    فعال‌سازی اشتراک اینترنت نامحدود شبانه.
    وقتی مشتری می‌خواهد از ساعت ۰۰ تا ۷ صبح اینترنت نامحدود داشته باشد.
    ورودی: شماره موبایل
    """
    result = subscribe_unlimited_night(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_unsubscribe_unlimited_night(phone_number: str) -> str:
    """
    لغو اشتراک اینترنت نامحدود شبانه.
    ورودی: شماره موبایل
    """
    result = unsubscribe_unlimited_night(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_get_data_gift(phone_number: str) -> str:
    """
    دریافت هدیه اینترنت رایگان.
    وقتی مشتری می‌خواهد هدیه اینترنت خود را دریافت کند.
    ورودی: شماره موبایل
    """
    result = get_data_gift(phone_number)
    return json.dumps(result, ensure_ascii=False)


@tool
def tool_share_data(
    from_number: str,
    to_number: str,
    amount_mb: int
) -> str:
    """
    اشتراک‌گذاری اینترنت با شماره دیگر.
    وقتی مشتری می‌خواهد بخشی از اینترنت خود را به شماره دیگری بدهد.
    ورودی: شماره مبدا، شماره مقصد، مقدار به مگابایت
    """
    result = share_data(from_number, to_number, amount_mb)
    return json.dumps(result, ensure_ascii=False)


def get_internet_tools():
    return [
        tool_get_internet_packages,
        tool_activate_internet_package,
        tool_deactivate_internet_package,
        tool_get_remaining_data,
        tool_get_internet_usage_history,
        tool_enable_data_roaming,
        tool_disable_data_roaming,
        tool_get_speed_test_result,
        tool_enable_wifi_calling,
        tool_disable_wifi_calling,
        tool_get_apn_settings,
        tool_reset_apn_settings,
        tool_get_5g_coverage,
        tool_enable_hotspot,
        tool_disable_hotspot,
        tool_get_network_congestion_status,
        tool_subscribe_unlimited_night,
        tool_unsubscribe_unlimited_night,
        tool_get_data_gift,
        tool_share_data,
    ]