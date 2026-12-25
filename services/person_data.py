"""
API.IR Python SDK
استعلام مشخصات هویتی 2
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PersonData"


def person_data(national_code: str, birth_date: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام مشخصات هویتی و زنده بودن به‌همراه عکس کارت ملی

    :param national_code: کد ملی
    :param birth_date: تاریخ تولد شمسی با قالب 1370/1/1
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["firstName"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
    }, timeout)
