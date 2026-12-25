"""
API.IR Python SDK
وب سرویس معاینه فنی خودرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/TechnicalInspection"


def technical_inspection(plate_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام معاینه فنی خودرو یا موتورسیکلت و تاریخ انقضای آن

    :param plate_number: پلاک خودرو یا موتورسیکلت
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["statusDescription"]
    """
    return request(URL, {
        "plateNumber": plate_number,
    }, timeout)
