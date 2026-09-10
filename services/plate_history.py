"""
API.IR Python SDK — استعلام تاریخچه پلاک

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/PlateHistory"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def plate_history(
    national_code: str,
    plate_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام تاریخچه پلاک

    با سرویس «تاریخچه پلاک» می توانید با وارد کردن شماره پلاک و کد ملی مالک، می‌توانید تاریخچه کامل پلاک، مدل خودرو، سال ساخت، و تاریخ نصب و جداسازی آن را در یک نگاه مشاهده کنید. این سرویس نه تنها اطلاعات دقیق و قابل پیگیری در اختیار شما می‌گذارد، بلکه مدیریت خودروها و پلاک‌ها را سریع، شفاف و امن می‌کند. برای کسب‌وکارها، سازمان‌ها یا هر فردی که نیاز به بررسی دقیق سوابق پلاک دارد، «تاریخچه پلاک» راهکاری کاربردی و هوشمند است.

    :param national_code: کد ملی
    :param plate_number: پلاک به فرمت : ایران 11 – 1111 ب 11
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - plateHistory (list[dict] با کلیدهای vehicleSystem، vehicleType، installDate، detachDate، vehicleModel): تاریخچه پلاک
        - description (str): شرح / وضعیت پلاک
        - serialNumber (str): شماره سریال پلاک
    """
    return request(URL, {
        "nationalCode": national_code,
        "plateNumber": plate_number,
    }, timeout=timeout)
