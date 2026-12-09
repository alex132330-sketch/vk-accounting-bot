# ВКонтакте-бот: каталог услуг по бухгалтерскому и налоговому учету в РФ

import sys
import asyncio

from vkbottle import Bot
from vkbottle.tools.mini_types.bot import MessageEventMin
from vkbottle_types.events import GroupEventType

import keyboards as kb
from config import ADMIN_LINKS, ACCOUNTANT_PHONE, VK_TOKEN
from services import get_prices, get_service, get_services

print(f"✅ Импорты OK. Токен: {VK_TOKEN[:10]}...", file=sys.stderr)

bot = Bot(VK_TOKEN)

WELCOME = (
    "👋 Здравствуйте! Это бот компании по ведению бухгалтерского и "
    "налогового учета в РФ.\n\n"
    "Выберите раздел в меню ниже:"
)


# --- Тексты разделов ---

def _services_text() -> str:
    return "📋 Выберите направление услуг:"


def _service_text(service_id: str) -> str:
    service = get_service(service_id)
    if service is None:
        return "❌ Услуга не найдена."
    return f"🔹 {service['title']}\n\n{service['description']}"


def _price_text() -> str:
    lines = ["💰 Базовые цены на услуги:", ""]
    for i, item in enumerate(get_prices(), start=1):
        lines.append(f"{i}. {item['title']} — {item['price']}")
    return "\n".join(lines)


def _contacts_text() -> str:
    lines = [
        "📞 Связаться с бухгалтером:",
        "",
        f"Телефон: {ACCOUNTANT_PHONE}",
        "",
        "Личные сообщения ВКонтакте:",
    ]
    for link in ADMIN_LINKS:
        lines.append(f"• {link['title']}: {link['url']}")
    return "\n".join(lines)


# --- Обработчики обычных (текстовых) кнопок главного меню ---

@bot.on.message(payload={"cmd": kb.CMD_SERVICES})
async def services_menu(message) -> None:
    await message.answer(_services_text(), keyboard=str(kb.services_list()))


@bot.on.message(payload={"cmd": kb.CMD_PRICE})
async def price_menu(message) -> None:
    await message.answer(_price_text(), keyboard=str(kb.back_to_menu()))


@bot.on.message(payload={"cmd": kb.CMD_CONTACTS})
async def contacts_menu(message) -> None:
    await message.answer(_contacts_text(), keyboard=str(kb.back_to_menu()))


@bot.on.message(text=["/start", "/help", "начать", "меню", "главное меню"])
async def cmd_start(message) -> None:
    await message.answer(WELCOME, keyboard=str(kb.main_menu()))


@bot.on.message()
async def fallback(message) -> None:
    await message.answer(WELCOME, keyboard=str(kb.main_menu()))


# --- Обработчик callback-кнопок (inline-кнопки) ---

@bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=MessageEventMin)
async def callback_handler(event: MessageEventMin) -> None:
    await event.send_empty_answer()

    payload = event.payload or {}
    cmd = payload.get("cmd")

    if cmd == kb.CMD_SERVICES:
        await event.send_message(_services_text(), keyboard=str(kb.services_list()))
    elif cmd == kb.CMD_SERVICE:
        service_id = payload.get("id", "")
        await event.send_message(_service_text(service_id), keyboard=str(kb.back_to_services()))
    elif cmd == kb.CMD_PRICE:
        await event.send_message(_price_text(), keyboard=str(kb.back_to_menu()))
    elif cmd == kb.CMD_CONTACTS:
        await event.send_message(_contacts_text(), keyboard=str(kb.back_to_menu()))
    elif cmd == kb.CMD_MENU:
        await event.send_message(WELCOME, keyboard=str(kb.main_menu()))


# --- Запуск ---

if __name__ == "__main__":
    print("🚀 Запускаю bot.run()...", file=sys.stderr)
    try:
        bot.run()
    except Exception as e:
        print(f"❌ ОШИБКА: {type(e).__name__}: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()