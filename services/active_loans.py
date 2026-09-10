"""
API.IR Python SDK — استعلام تسهیلات فعال بانکی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ActiveLoans"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def active_loans(
    national_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تسهیلات فعال بانکی

    وب‌سرویس استعلام تسهیلات فعال روشی آسان برای مشاهده تسهیلات و وام‌های فعال مشتری است. از مجموع وام‌های دریافتی و مانده بدهی گرفته تا تسهیلات سررسید گذشته یا معوق اطلاع یابید. این سرویس یکی از روش های ایده‌آل برای اعتبارسنجی، تصمیم‌گیری مالی و افزایش شفافیت در فروش اقساطی خواهد بود

    :param national_code: کد ملی یا شناسه ملی
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - count (int): تعداد تسهیلات فعال کاربر
        - info (dict با کلیدهای nationalCode، name، totalAmount، debtTotalAmount، pastExpiredTotalAmount، deferredTotalAmount، suspiciousTotalAmount، dishonored)
    """
    return request(URL, {
        "nationalCode": national_code,
    }, timeout=timeout)
