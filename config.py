# Конфигурация бота

import os

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def _load_token() -> str:
    """Токен из .env (VK_BOT_TOKEN=...), затем из переменной окружения,
    иначе заглушка."""
    env_file = os.path.join(_BASE_DIR, ".env")
    if os.path.exists(env_file):
        with open(env_file, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line.startswith("VK_BOT_TOKEN="):
                    token = line.split("=", 1)[1].strip().strip('"').strip("'")
                    if token:
                        return token
    return os.environ.get("VK_BOT_TOKEN", "YOUR_VK_TOKEN")


# Токен бота (получить: https://dev.vk.com/ru/api/bots/getting-started)
VK_TOKEN = _load_token()

# Контакты бухгалтера
ACCOUNTANT_PHONE = "+7 (999) 123-45-67"

# Ссылки на личку администратора
ADMIN_LINKS = [
    {"title": "Личка администратора (ВК)", "url": "https://vk.com/write123456789"},
    {"title": "Личка бухгалтера (ВК)", "url": "https://vk.com/write876543210"},
]
