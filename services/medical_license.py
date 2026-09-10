"""
API.IR Python SDK — استعلام اعتبار پروانه پزشکی

https://api.ir
"""

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/MedicalLicense"

# مهلت پیش‌فرض این سرویس به ثانیه — پاسخ شامل فهرست تصاویر QR به‌صورت Base64 است
TIMEOUT = 120


def medical_license(
    medical_code: str,
    timeout: int = TIMEOUT,
) -> ApiResult:
    """
    استعلام اعتبار پروانه پزشکی

    با این وب سرویس می توانید اعتبار پروانه پزشکی را استعلام بگیرید

    :param medical_code: کد پیگیری مجوز
    :param timeout: مهلت پاسخ به ثانیه؛ پیش‌فرض این سرویس 120 ثانیه — پاسخ شامل فهرست تصاویر QR به‌صورت Base64 است
    :return: مقدار data یک dict با کلیدهای زیر است:
        - firstName (str): نام
        - lastName (str): نام خانوادگی
        - medicalCode (str): کد نظام پزشکی
        - degree (str): مدرک تحصیلی
        - city (str): شهر
        - membershipType (str): نوع عضویت
        - licenses (list[dict] با کلیدهای licenseType، licenseCity، relatedDegree، expireDate، qrCodeBase64، isActive): لیست مجوزها
    """
    return request(URL, {
        "medicalCode": medical_code,
    }, timeout=timeout)
