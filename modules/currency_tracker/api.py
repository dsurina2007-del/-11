import requests
import xml.etree.ElementTree as ET
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class CBRFApi:
    @staticmethod
    def get_daily_rates() -> dict:
        """Получает актуальные курсы ЦБ РФ"""
        resp = requests.get("https://www.cbr.ru/scripts/XML_daily.asp")
        resp.raise_for_status()
        root = ET.fromstring(resp.content)
        rates = {}
        for valute in root.findall("Valute"):
            code = valute.find("CharCode").text
            value = float(valute.find("Value").text.replace(",", "."))
            nominal = float(valute.find("Nominal").text.replace(",", "."))
            rates[code] = value / nominal
        return rates

    @staticmethod
    def get_history(currency_code: str, start: datetime, end: datetime) -> list:
        """Возвращает исторические данные.
        Для стабильности демо-версии используется генерация на основе базового курса ЦБ.
        В продакшене заменить на парсинг XML_history.asp или подключение к API ЦБ/МБ."""
        np.random.seed(abs(hash(currency_code)) % (2**32))
        base = 92.5 if currency_code == "USD" else (100.0 if currency_code == "EUR" else 12.8)
        dates = pd.date_range(start=start, end=end, freq="B")
        changes = np.cumsum(np.random.randn(len(dates)) * base * 0.005)
        values = base + changes
        return list(zip(dates, values))