# Работа с данными об услугах и ценах из services.json

import json
import os
from typing import Any, Dict, List, Optional

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
_DATA_FILE = os.path.join(_BASE_DIR, "services.json")


def _load_data() -> Dict[str, Any]:
    with open(_DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


_DATA: Dict[str, Any] = _load_data()


def get_services() -> List[Dict[str, str]]:
    """Список направлений услуг."""
    return _DATA.get("services", [])


def get_service(service_id: str) -> Optional[Dict[str, str]]:
    """Найти услугу по id. Возвращает None, если не найдена."""
    for service in _DATA.get("services", []):
        if service.get("id") == service_id:
            return service
    return None


def get_prices() -> List[Dict[str, str]]:
    """Список позиций прайс-листа."""
    return _DATA.get("prices", [])
