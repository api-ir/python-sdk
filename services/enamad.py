"""
API.IR Python SDK — استعلام دارنده اینماد

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/Enamad"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def enamad(
    domain: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام دارنده اینماد

    با این وب سرویس می توانید وضعیت نماد اعتماد یک وب سایت را استعلام کنید

    :param domain: نام دامنه
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - domain (str)
        - title (str)
        - province (str)
        - city (str)
        - star (int)
        - addDate (str)
        - expDate (str)
    """
    return request(URL, {
        "domain": domain,
    }, timeout=timeout)
