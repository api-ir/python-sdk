"""
API.IR Python SDK
هسته؛ تنها فایلی که درخواست HTTP ارسال می‌کند

https://api.ir
"""

import re
from typing import Any, Dict, Optional

import requests
import urllib3

from . import config

# اگر اعتبارسنجی SSL خاموش باشد، هشدار InsecureRequestWarning در هر درخواست چاپ می‌شود.
# فقط همین‌جا و فقط در همین حالت ساکت می‌شود؛ خاموش کردن SSL_VERIFY امنیت ارتباط را از بین می‌برد.
if not config.SSL_VERIFY:
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

ApiResult = Dict[str, Any]

# پیام پیش‌فرض خطا پیش از دریافت پاسخ سرور
DEFAULT_MESSAGE = "درخواست ناموفق بود."

# پیام کلیدی که قابل قرار گرفتن در هدر نیست؛ مقدار کلید در پیام نمی‌آید
INVALID_TOKEN_MESSAGE = "کلید قالب درستی ندارد؛ آن را دوباره از پنل https://p.api.ir کپی کنید."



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
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: dict با کلیدهای success / code / message / data
    """
    # ۱) نمونه‌ی خروجی — قبل از try ساخته می‌شود و در هر شرایطی همین برگردانده می‌شود
    result = error(DEFAULT_MESSAGE)

    try:
        # ۲) ارتباط با سرور
        # کلید با نویسه‌ی غیرمجاز پیش از ارسال رد می‌شود، چون متن خطای requests مقدار هدر را دارد
        token = str(config.TOKEN or "").strip()
        if not re.fullmatch("[ -~]*", token):
            raise ValueError(INVALID_TOKEN_MESSAGE)

        # پارامترهای بدون مقدار ارسال نمی‌شوند
        response = requests.post(
            url,
            json={key: value for key, value in payload.items() if value is not None},
            headers={"Accept": "application/json", "Authorization": f"Bearer {token}"},
            timeout=config.TIMEOUT if timeout is None else timeout,
            verify=config.SSL_VERIFY,
        )

        # پاسخ سرور، با هر کد HTTP، با همان نام و مقدار OpenAPI برمی‌گردد
        # JSON نامعتبر یا خارج از قالب → استثنا → except
        envelope = response.json()

        if not isinstance(envelope, dict) or "success" not in envelope:
            raise ValueError("پاسخ سرور قالب استاندارد ندارد.")

        code = int(envelope.get("code") or 0)

        # پر کردن result — آخرین دستور داخل try
        result["success"] = envelope["success"] is True
        result["code"] = code
        result["message"] = envelope.get("message")
        result["data"] = envelope.get("data")

    except Exception as exc:
        # ۳) هر خطایی (اتصال، Timeout، SSL، JSON نامعتبر) — فقط message پر می‌شود
        result["message"] = str(exc) or type(exc).__name__

    # ۴) تنها نقطه‌ی بازگشت
    return result
