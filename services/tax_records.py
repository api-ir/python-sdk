"""
API.IR Python SDK
استعلام پرونده ها مالیاتی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TaxRecords"


def tax_records(inquiry_code: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام پرونده‌های مالیاتی و وضعیت ثبت‌نام اشخاص حقیقی و حقوقی

    :param inquiry_code: شماره ملی، شناسه ملی، شماره فراگیر، شماره رهگیری یا شماره اقتصادی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["records"]
    """
    return request(URL, {
        "inquiryCode": inquiry_code,
    }, timeout)
