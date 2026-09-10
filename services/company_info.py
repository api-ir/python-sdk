"""
API.IR Python SDK — استعلام شخص حقوقی

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyInfo"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def company_info(
    national_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام شخص حقوقی

    این وب سرویس با دریافت شناسه ملی، اطلاعات ثبتی آن شخص حقوقی ( شرکت یا موسسه یا سازمان) را استعلام می نماید. این سرویس برای اعتبار سنجی و استعلام دقیق مشخصات شخص حقوقی کاربرد دارد

    :param national_id: شناسه ملی شرکت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - companyType (str): نوع شرکت
        - name (str): نام شرکت
        - nationalID (int): شناسه ملی
        - registerNumber (int): شماره ثبت
        - registerDate (str): تاریخ ثبت
        - active (bool): وضعیت فعال بودن
        - address (str): آدرس ثبتی
        - postalCode (str): کد پستی
        - province (str): استان
        - city (str): شهر
        - endDate (str): تاریخ انحلال
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout=timeout)
