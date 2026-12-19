from telegram import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo, ReplyKeyboardRemove
from telegram.ext import Application, CommandHandler

from config import TOKEN, MINI_APP_URL


def mini_app_keyboard():
    if not MINI_APP_URL:
        return None
    return InlineKeyboardMarkup(
        [[InlineKeyboardButton("🌍 Открыть EasyTrip", web_app=WebAppInfo(url=MINI_APP_URL))]]
    )


async def start_command(update, context):
    message = update.effective_message
    if not MINI_APP_URL:
        await message.reply_text(
            "🌍 Добро пожаловать в EasyTrip!\n\n"
            "Mini App пока не подключён. Проверьте переменную MINI_APP_URL в настройках окружения.",
            reply_markup=ReplyKeyboardRemove(),
        )
        return

    await message.reply_text(
        "🌍 Добро пожаловать в EasyTrip!\n\n"
        "Планируйте путешествия, находите авиабилеты и отели, "
        "сохраняйте маршруты и собирайте штампы в цифровом паспорте.\n\n"
        "Нажмите кнопку ниже, чтобы открыть приложение.",
        reply_markup=mini_app_keyboard(),
    )
    # Удаляем старую постоянную клавиатуру, если она осталась от прежней версии бота.
    await message.reply_text(
        "Для быстрого входа используйте кнопку меню «Открыть EasyTrip».",
        reply_markup=ReplyKeyboardRemove(),
    )


async def open_miniapp(update, context):
    if not MINI_APP_URL:
        await update.effective_message.reply_text(
            "📱 Mini App пока не подключён. Проверьте переменную MINI_APP_URL в настройках окружения."
        )
        return

    await update.effective_message.reply_text(
        "Откройте EasyTrip:",
        reply_markup=mini_app_keyboard(),
    )


async def help_command(update, context):
    await update.effective_message.reply_text(
        "🌍 EasyTrip — сервис для планирования путешествий.\n\n"
        "/start — приветствие и запуск приложения\n"
        "/app — открыть EasyTrip\n"
        "/help — помощь"
    )


def main():
    if not MINI_APP_URL:
        print("ВНИМАНИЕ: MINI_APP_URL не задан — кнопка открытия приложения будет недоступна.")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("app", open_miniapp))
    app.add_handler(CommandHandler("help", help_command))

    print("EasyTrip Bot запущен...")
    app.run_polling()


if __name__ == "__main__":
    main()
