"""
API.IR Python SDK — استعلام اگهی های روزنامه رسمی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyNewspapers"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def company_newspapers(
    national_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام اگهی های روزنامه رسمی

    این وب سرویس اطلاعات آگهی‌های منتشر شده در روزنامه‌های رسمی و محلی شرکت ها استعلام می نماید. این سرویس برای بررسی صحت آگهی‌ها، اطلاع‌رسانی قانونی و پیگیری موضوعات مرتبط با کسب‌وکارها و افراد کاربردی است.

    :param national_id: شناسه ملی شرکت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک list از dict است؛ کلیدهای هر عضو:
        - newsID (int): شناسه
        - title (str): عنوان
        - nationalID (str): شناسه ملی
        - description (str): متن روزنامه
        - capital (int): مقدار افزایش/کاهش سرمایه
        - publicationDate (str): تاریخ انتشار
        - number (str): شماره روزنامه
        - city (str): شهر روزنامه
        - page (int): صفحه روزنامه
        - letterDate (str): تاریخ نامه
        - letterNumber (str): شماره نامه
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout=timeout)
