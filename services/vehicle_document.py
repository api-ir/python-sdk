"""
API.IR Python SDK
استعلام کارت و سند خودرو
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleDocument"


def vehicle_document(national_code: str, plate_number: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام وضعیت کارت خودرو و سند مالکیت

    :param national_code: کد ملی
    :param plate_number: پلاک خودرو
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["cardIssuanceDate"]
    """
    return request(URL, {
        "nationalCode": national_code,
        "plateNumber": plate_number,
    }, timeout)
