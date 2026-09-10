"""
API.IR Python SDK — استعلام تعداد چک برگشتی پرو

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/UnpaidChequePro"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def unpaid_cheque_pro(
    national_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تعداد چک برگشتی پرو

    در نسخه پرو علاوه بر تعداد چک و مبلغ چک برگشتی، لیست چک ها به همراهه اطلاع شعبه برگشت دهنده چک نیز برگردانده می شود. این سرویس به بانک ها و کسب وکارها کمک می کند تا ریسک اعتباری مشتریان را بهتر ارزیابی و مدیریت کنند. این نسخه فقط به شرکت ها و سازمان ها قابل ارائه می باشد

    :param national_code: کد ملی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - nationalCode (str): کد ملی کاربر
        - legalId (str): شناسه ملی شخص حقوقی
        - name (str): نام و نام خانوادگی کاربر
        - count (int): تعداد چک برگشتی
        - chequeList (list[dict] با کلیدهای accountNumber، amount، bouncedAmount، bankCode، branchCode، branchDescription، dishonoringBranchName، dishonorReason، branchCodeBounced، chequeDate، backDate، chequeID، chequeNumber): لیست چک‌های برگشتی کاربر
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout=timeout)
