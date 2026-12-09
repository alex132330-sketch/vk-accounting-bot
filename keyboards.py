# Построение клавиатур бота

from vkbottle import Callback, Keyboard, Text

from services import get_services

# Payload-команды для навигации
CMD_SERVICES = "services"
CMD_SERVICE = "service"
CMD_PRICE = "price"
CMD_CONTACTS = "contacts"
CMD_MENU = "menu"


def main_menu() -> Keyboard:
    """Главное меню (обычная клавиатура под полем ввода)."""
    return (
        Keyboard(one_time=False, inline=False)
        .add(Text("📋 Услуги", {"cmd": CMD_SERVICES}))
        .row()
        .add(Text("💰 Прайс-лист", {"cmd": CMD_PRICE}))
        .row()
        .add(Text("📞 Связаться с бухгалтером", {"cmd": CMD_CONTACTS}))
    )


def services_list() -> Keyboard:
    """Inline-кнопки со списком направлений услуг."""
    keyboard = Keyboard(inline=True)
    for i, service in enumerate(get_services()):
        if i > 0:
            keyboard.row()
        keyboard.add(Callback(service["title"], {"cmd": CMD_SERVICE, "id": service["id"]}))
    return keyboard


def back_to_services() -> Keyboard:
    """Кнопка «Назад» на экране описания услуги."""
    return Keyboard(inline=True).add(Callback("⬅️ Назад", {"cmd": CMD_SERVICES}))


def back_to_menu() -> Keyboard:
    """Кнопка «Назад» на экранах прайс-листа и контактов."""
    return Keyboard(inline=True).add(Callback("⬅️ Назад", {"cmd": CMD_MENU}))
