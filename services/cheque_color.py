"""
API.IR Python SDK
استعلام رنگ چک صیادی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChequeColor"


def cheque_color(national_code: str, is_company: bool, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام رنگ چک صیادی برای سنجش ریسک معامله

    :param national_code: کد ملی یا شناسه ملی
    :param is_company: شخص حقوقی True و شخص حقیقی False
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["chequeColor"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "isCompany": is_company,
    }, timeout)
