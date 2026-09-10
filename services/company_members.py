"""
API.IR Python SDK — استعلام اعضای هیئت مدیره

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/CompanyMembers"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def company_members(
    national_id: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام اعضای هیئت مدیره

    فهرست اعضای هیئت مدیره یک شرکت یا سازمان را همراه با اطلاعات مربوط به سمت‌ها و وضعیت آنها ارائه می‌دهد. این سرویس برای بررسی ساختار مدیریتی و بازرسین و هیئت مدیره کاربرد دارد.

    :param national_id: شناسه ملی شرکت
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - boardMembers (list[dict] با کلیدهای nationalID، firstName، lastName، roleCode، roleName): اعضاء شرکت
        - shareHolders (list[dict] با کلیدهای nationalID، firstName، lastName، percentage): سهامدار
    """
    return request(URL, {
        "nationalID": national_id,
    }, timeout=timeout)
