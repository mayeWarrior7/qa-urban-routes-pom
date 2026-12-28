import json
import time
from urllib import request
from urllib.error import URLError
from selenium.common.exceptions import WebDriverException


# Constante para el número de reintentos al leer el código SMS
MAX_RETRIES = 10


def is_url_reachable(url):
    """Devuelve True solo si el servidor responde con HTTP 200."""
    try:
        with request.urlopen(url, timeout=5) as response:
            return response.status == 200
    except (URLError, ValueError):
        return False


def retrieve_phone_code(driver) -> str:
    """Obtiene el código SMS de confirmación desde los logs de rendimiento del navegador."""
    code = None
    for _ in range(MAX_RETRIES):
        try:
            logs = [
                log.get("message")
                for log in driver.get_log("performance")
                if log.get("message")
                and "api/v1/number?number=" in log.get("message")
            ]
            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                body = driver.execute_cdp_cmd(
                    "Network.getResponseBody",
                    {"requestId": message_data["params"]["requestId"]},
                )
                code = "".join([x for x in body["body"] if x.isdigit()])
                if code:
                    return code
        except WebDriverException:
            time.sleep(1)
            continue
        time.sleep(1)
    if not code:
        raise Exception(
            "No se encontró el código de confirmación del teléfono.\n"
            "Utiliza 'retrieve_phone_code' solo después de haber solicitado el código en tu aplicación."
        )
    return code
