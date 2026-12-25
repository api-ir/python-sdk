"""
API.IR Python SDK
استعلام مشخصات چک صیادی
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChequeInfo"


def cheque_info(cheque_id: str, timeout: Optional[int] = None) -> ApiResult:
    """
    استعلام مشخصات کامل چک صیادی با شناسه چک

    :param cheque_id: شناسه چک صیادی
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["name"]
    """
    return request(URL, {
        "chequeID": cheque_id,
    }, timeout)
