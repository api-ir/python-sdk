"""
API.IR Python SDK — استعلام رنگ چک صیادی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ChequeColor"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def cheque_color(
    national_code: str,
    is_company: bool,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام رنگ چک صیادی

    سرویس «استعلام رنگ چک» به شما کمک می‌کند قبل از دریافت چک، از اعتبار مالی صادرکننده مطمئن شوید. با یک استعلام ساده و سریع، وضعیت چک به‌صورت رنگی و کاملاً قابل‌فهم نمایش داده می‌شود و میزان ریسک معامله را مشخص می‌کند. این سرویس ابزاری هوشمند برای کاهش خطرات مالی، افزایش اطمینان در معاملات و تصمیم‌گیری آگاهانه‌تر در کسب‌وکار شماست.

    :param national_code: کد ملی یا شناسه ملی
    :param is_company: حقوقی یا حقیقی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - chequeColor (str): کد رنگ چک
        - chequeColorCode (int): سفید=1 زرد=2 نارنجی=3 قهوه‌ای=4 قرمز=5
    """
    return request(URL, {
        "nationalCode": national_code,
        "isCompany": is_company,
    }, timeout=timeout)
