"""
API.IR Python SDK — استعلام شبا با شماره حساب

https://api.ir
"""

from typing import Optional

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/BankAccountInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def bank_account_info(
    account_number: str,
    bank_code: Optional[str] = None,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام شبا با شماره حساب

    این وب سرویس شماره حساب بانکی را استعلام کرده و شماره شبا را متعلق به آن حساب را ارائه می دهد

    :param account_number: شماره حساب بانکی
    :param bank_code: مرکزی=010 صنعت‌ومعدن=011 ملت=012 رفاه=013 مسکن=014 سپه=015 کشاورزی=016 ملی=017 تجارت=018 صادرات=019 توسعه‌صادرات=020 پست‌بانک=021 توسعه‌تعاون=022 کارآفرین=053 پارسیان=054 اقتصادنوین=055 سامان=056 پاسارگاد=057 سرمایه=058 سینا=059 مهرایران=060 شهر=061 آینده=062 گردشگری=064 دی=066 ایران‌زمین=069 رسالت=070 ملل=075 خاورمیانه=080 (اختیاری)
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - iban (str): شماره شبا
        - active (bool): وضعیت فعال بودن
        - owners (list[str]): مالک کارت
    """
    payload = {
        "accountNumber": account_number,
    }
    if bank_code is not None:
        payload["bankCode"] = bank_code
    return request(URL, payload, timeout=timeout)
