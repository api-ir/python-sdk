"""
API.IR Python SDK — استعلام پلاک های فعال

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/ActivePlates"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def active_plates(
    national_code: str,
    mobile: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام پلاک های فعال

    سرویس «لیست پلاک‌های فعال» امکان دسترسی ساده و امن به تمام پلاک‌های فعال متعلق به یک فرد را فراهم می‌کند. با وارد کردن کد ملی و شماره موبایل، می‌توانید فهرست کامل پلاک‌ها، وضعیت فعال یا فک‌شده بودن هر پلاک، تاریخ فک و توضیحات مربوط به آن را مشاهده کنید. این سرویس برای مدیریت خودروها، بررسی سوابق مالکیت و کنترل دارایی‌ها بسیار کاربردی است و به افراد و سازمان‌ها اجازه می‌دهد اطلاعات پلاک‌ها را بدون پیچیدگی فنی، سریع و دقیق در اختیار داشته باشند.

    :param national_code: کد ملی صاحب خودرو
    :param mobile: شماره موبایل صاحب خودرو
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک list از dict است؛ کلیدهای هر عضو:
        - nationalCode (str): کد ملی دارنده پلاک
        - plateNumber (str): شماره پلاک خودرو
        - revoked (bool): وضعیت فک پلاک
        - revokedDate (str): تاریخ و زمان فک پلاک
        - revokedDescription (str): توضیحات فک پلاک
        - serialNumber (str): شماره سریال پلاک
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
    }, timeout=timeout)
