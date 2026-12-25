"""
API.IR Python SDK
تبدیل لوکیشن به آدرس
https://api.ir
"""
from typing import Optional

from ..core import ApiResult, request

URL = "https://s.api.ir/api/sw1/GeoToAddress"


def geo_to_address(latitude: float, longitude: float, timeout: Optional[int] = None) -> ApiResult:
    """
    تبدیل مختصات جغرافیایی به استان، شهر و آدرس

    :param latitude: مختصات Latitude
    :param longitude: مختصات Longitude
    :param timeout: مقدار Timeout به ثانیه؛ None یعنی مقدار سراسری
    :return: نتیجه در result["data"]، مثل result["data"]["city"]
    """
    return request(URL, {
        "latitude": latitude,
        "longitude": longitude,
    }, timeout)
