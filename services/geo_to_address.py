"""
API.IR Python SDK — تبدیل لوکیشن به آدرس

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/GeoToAddress"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def geo_to_address(
    latitude: float,
    longitude: float,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    تبدیل لوکیشن به آدرس

    این وب سرویس با دریافت مختصات نقطه Latitude و Longitude آدرس را بر می گرداند. خروجی این وب سرویس استان، شهر و آدرس است

    :param latitude: طول جغرافیایی
    :param longitude: عرض جغرافیایی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - province (str): استان
        - city (str): شهر
        - address (str): آدرس
    """
    return request(URL, {
        "latitude": latitude,
        "longitude": longitude,
    }, timeout=timeout)
