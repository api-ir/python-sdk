"""
API.IR Python SDK — استعلام خدمت سربازی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MilitaryStatus"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def military_status(
    national_code: str,
    birth_date: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام خدمت سربازی

    این وب سرویس با دریافت کد ملی، کد وضعیت نظام وظیفه، توضیحات مرتبط با وضعیت خدمت و تاریخ اتمام معافیت موقت (در صورت وجود) را ارائه می دهد. این سرویس برای احراز اصالت و بررسی وضعیت نظام وظیفه افراد در فرآیندهای استخدامی و اداری کاربرد دارد.

    :param national_code: کد ملی شخص جهت استعلام وضعیت نظام وظیفه
    :param birth_date: تاریخ تولد شخص به فرمت yyyy/mm/dd
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - isAllowed (bool): مجاز بودن شخص از نظر وضعیت نظام وظیفه
    """
    return request(URL, {
        "nationalCode": national_code,
        "birthDate": birth_date,
    }, timeout=timeout)
