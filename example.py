"""
API.IR Python SDK
نمونه‌ی استفاده؛ تست اتصال و کلید با سرویس رایگان Echo

https://api.ir
"""

from apiir import echo

# این سرویس هزینه ندارد
result = echo("علی")

if not result["success"]:
    print(f"اتصال برقرار نشد: {result['message']} (code: {result['code']})")
elif result["data"]["tokenStatus"] is not True:
    # سرویس Echo با کلید نامعتبر هم موفق است؛ درستی کلید در tokenStatus می‌آید
    print("اتصال برقرار است؛ کلید خود را در APIIR_TOKEN تنظیم کنید.")
else:
    print(f"اتصال و کلید درست است: {result['data']['greeting']}")
