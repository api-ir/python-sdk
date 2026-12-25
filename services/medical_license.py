"""
API.IR Python SDK
استعلام اعتبار پروانه پزشکی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MedicalLicense"


def medical_license(medical_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام اعتبار پروانه پزشکی

    :param medical_code: کد پیگیری مجوز
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["firstName"]
    """
    return request(URL, {
        "medicalCode": medical_code,
    }, timeout)
