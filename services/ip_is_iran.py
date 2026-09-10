"""
API.IR Python SDK — وب سرویس تشخیص IP ایرانی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/IPIsIran"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def ip_is_iran(
    ip: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس تشخیص IP ایرانی

    ایرانی بودن IP کاربر را مشخص می کند

    :param ip: آی پی ورژن 4
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data از نوع bool است
    """
    return request(URL, {
        "ip": ip,
    }, timeout=timeout)
