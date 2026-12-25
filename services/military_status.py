"""
API.IR Python SDK
استعلام خدمت سربازی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MilitaryStatus"


def military_status(national_code: str, birth_date: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام وضعیت نظام وظیفه با کد ملی و تاریخ تولد

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد شمسی با قالب 1370/05/20
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["isAllowed"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
    }, timeout)
