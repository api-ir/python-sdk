"""
API.IR Python SDK — وب سرویس استعلام خلافی خودرو

https://api.ir
"""

from .. import config
from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/VehicleViolation"

# مهلت پیش‌فرض این سرویس به ثانیه — استعلام سبک، از تنظیم سراسری
TIMEOUT = config.TIMEOUT


def vehicle_violation(
    national_code: str,
    mobile: str,
    plate_number: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    وب سرویس استعلام خلافی خودرو

    از طریق این وب سرویس می تواند میزان خلافی های خودرو را استعلام نمود.

    :param national_code: nationalCode
    :param mobile: mobile
    :param plate_number: پلاک به فرمت : ایران 11 – 1111 ب 11
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 30 ثانیه — استعلام سبک، از تنظیم سراسری
    :return: مقدار data یک dict با کلیدهای زیر است:
        - violations (list[dict] با کلیدهای id، type، description، code، price، city، location، serial، dataValue، barcode، license، billId، paymentId، date، dateEn، isPayable، policemanCode، hasImage): لیست خلافی‌های خودرو
        - totalAmount (int): مبلغ کل جریمه‌ها
        - count (int): تعداد
    """
    return request(URL, {
        "nationalCode": national_code,
        "mobile": mobile,
        "plateNumber": plate_number,
    }, timeout=timeout)
