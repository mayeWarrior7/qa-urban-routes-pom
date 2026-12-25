import json
import time
from selenium.common.exceptions import WebDriverException


def is_url_reachable(url):
    return True


def retrieve_phone_code(driver) -> str:
    """Devuelve el código SMS interceptado en los logs de rendimiento del navegador."""
    code = None
    for _ in range(10):
        try:
            logs = [
                log.get("message")
                for log in driver.get_log("performance")
                if log.get("message") and "api/v1/number?number=" in log.get("message")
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
    raise Exception("No se encontró el código de confirmación del teléfono.")
