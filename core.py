"""
API.IR Python SDK — هسته
تنها فایلی که درخواست HTTP ارسال می‌کند

https://api.ir
"""

from typing import Any, Dict, Optional

import requests
import urllib3

from . import config

# اگر اعتبارسنجی SSL خاموش باشد، هشدار InsecureRequestWarning در هر درخواست چاپ می‌شود.
# فقط همین‌جا و فقط در همین حالت ساکت می‌شود؛ خاموش کردن SSL_VERIFY امنیت ارتباط را از بین می‌برد.
if not config.SSL_VERIFY:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

ApiResult = Dict[str, Any]

# پیام پیش‌فرض خطا وقتی سرویس پیامی نداده باشد
DEFAULT_MESSAGE = "درخواست ناموفق بود."


def error(message: str, code: int = 0) -> ApiResult:
    """ساخت خروجی خطا با همان ساختار پاسخ موفق"""
    return {
        "success": False,
        "code": code,
        "message": message,
        "data": None,
    }


def request(url: str, payload: Dict[str, Any], timeout: Optional[int] = None) -> ApiResult:
    """
    ارسال درخواست به وب‌سرویس‌های api.ir

    :param url: آدرس کامل و ثابت سرویس
    :param payload: بدنه‌ی درخواست
    :param timeout: مهلت پاسخ به ثانیه — از سرویس می‌آید؛ None یعنی مقدار سراسری
    :return: dict با کلیدهای success / code / message / data
    """
    # ۱) نمونه‌ی خروجی — قبل از try ساخته می‌شود و در هر شرایطی همین برگردانده می‌شود
    result = error(DEFAULT_MESSAGE)

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"Bearer {config.TOKEN}",
    }

    try:
        # ۲) ارتباط با سرور
        response = requests.post(
            url,
            json=payload,
            headers=headers,
            timeout=timeout or config.TIMEOUT,
            verify=config.SSL_VERIFY,
        )

        # پاسخ سرور، با هر کد HTTP، به قالب استاندارد تبدیل می‌شود
        # JSON نامعتبر یا خارج از قالب → استثنا → except
        envelope = response.json()

        if not isinstance(envelope, dict):
            raise ValueError("پاسخ سرور قالب استاندارد ندارد.")

        success = envelope.get("success") is True
        code = int(envelope.get("code") or 0)
        data = envelope.get("data")
        message = envelope.get("message") or None

        # کاربر هرگز نباید خطای بی‌پیام ببیند
        if not success and message is None:
            message = DEFAULT_MESSAGE

        # پر کردن result — آخرین دستور داخل try
        result["success"] = success
        result["code"] = code
        result["message"] = message
        result["data"] = data

    except Exception as exc:
        # ۳) هر خطایی (اتصال، مهلت پاسخ، SSL، JSON نامعتبر) — فقط message پر می‌شود
        result["message"] = str(exc) or type(exc).__name__

    # ۴) تنها نقطه‌ی بازگشت
    return result
