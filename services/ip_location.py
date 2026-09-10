"""
API.IR Python SDK — وب سرویس تشخیص موقعیت IP

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IPLocation"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def ip_location(
    ip: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس تشخیص موقعیت IP

    لوکیشن یک IP را بر می گرداند

    :param ip: آی پی ورژن 4
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - query (str): آی پی استعلام شده
        - status (str): وضعیت
        - country (str): کشور
        - countryCode (str): کد کشور
        - region (str): کد منطقه
        - regionName (str): نام منطقه
        - city (str): شهر
        - zip (str): کد پستی
        - lat (float): طول جغرافیایی
        - lon (float): عرض جغرافیایی
        - timezone (str): منطقه
        - isp (str): آی اس پی
        - org (str): سازمان
        - as (str): شناسه بین‌المللی سیستم شبکه
    """
    return request(URL, {
        "ip": ip,
    }, timeout=timeout)
