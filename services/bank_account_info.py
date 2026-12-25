"""
API.IR Python SDK
استعلام شبا با شماره حساب
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/BankAccountInfo"


def bank_account_info(
    account_number: str,
    bank_code: Optional[str] = None,
    timeout: Optional[int] = None,
) -> ApiResult:
    """
    استعلام شماره شبای متعلق به یک شماره حساب بانکی

    :param account_number: شماره حساب بانکی
    :param bank_code: کد سه‌رقمی بانک؛ فهرست کدها در نکته آمده است
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["iban"]
    """
    return request(URL, {
        "accountNumber": account_number,
        "bankCode": bank_code,
    }, timeout)
