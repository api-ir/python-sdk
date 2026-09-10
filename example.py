"""
API.IR Python SDK — نمونه استفاده
تنها فایلی که در آن print مجاز است

https://api.ir
"""

from apiir import echo, shahkar

# ۱) تست اتصال بدون هزینه با سرویس Echo — وضعیت کلید در data["tokenStatus"] برمی‌گردد
result = echo("علی")

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
elif result["data"]["tokenStatus"] is True:
    print(f"✅ اتصال برقرار و کلید معتبر است: {result['data']['greeting']}")
else:
    print("⚠️ اتصال برقرار است اما کلید APIIR_TOKEN تنظیم نشده یا نامعتبر است.")

# ۲) یک استعلام واقعی: تطابق شماره موبایل با کد ملی (شاهکار)
result = shahkar("0010007700", "09120000000", False)

if not result["success"]:
    print(f"❌ {result['message']} (code: {result['code']})")
else:
    print("✅ تطابق تایید شد." if result["data"] is True else "❌ تطابق ندارد.")
