import osimport os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"VARG Bot is running")

    def log_message(self, *args):
        pass

def start_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📖 ساخت داستان", "👤 شخصیت‌ها"],
        ["🌍 دنیای وارگ", "📄 وضعیت صفحات"],
        ["❓ راهنما"]
    ]
    markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "به ربات مانگاساز وارگ خوش آمدی!\n"
        "از منوی زیر یک گزینه انتخاب کن.",
        reply_markup=markup
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    choice = update.message.text

    if choice == "👤 شخصیت‌ها":
        answer = (
            "شخصیت اصلی: وارگ\n"
            "سن: حدود ۲۰ سال\n"
            "مو: مشکی\n"
            "چشم: خاکستری\n"
            "رتبه شروع: E\n"
            "ویژگی: آرام، باهوش و مسئولیت‌پذیر"
        )

    elif choice == "🌍 دنیای وارگ":
        answer = (
            "نام جهان: اَردان\n"
            "سبک: فانتزی تاریک، اکشن و ماجراجویی\n"
            "رتبه‌ها: E، D، C، B، A، S، SS، SS+، SSS، SSS+"
        )

    elif choice == "📖 ساخت داستان":
        answer = (
            "برای ساخت داستان، موضوع یا اتفاق موردنظرت "
            "را در یک پیام بنویس."
        )

    elif choice == "📄 وضعیت صفحات":
        answer = (
            "فصل اول وارگ شامل ۳۰ صفحه است.\n"
            "وضعیت: در حال آماده‌سازی"
        )

    elif choice == "❓ راهنما":
        answer = (
            "از دکمه‌های منو استفاده کن.\n"
            "برای شروع دوباره دستور /start را بفرست."
        )

    else:
        answer = "پیامت دریافت شد:\n" + choice

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN تنظیم نشده است")

    threading.Thread(
        target=start_server,
        daemon=True
    ).start()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
    )

    print("VARG Bot started")
    app.run_polling()

if __name__ == "__main__":
    main()
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

class HealthHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"VARG Bot is running")

    def log_message(self, *args):
        pass

def start_server():
    port = int(os.environ.get("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), HealthHandler)
    server.serve_forever()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["📖 ساخت داستان", "👤 شخصیت‌ها"],
        ["🌍 دنیای وارگ", "📄 وضعیت صفحات"],
        ["❓ راهنما"]
    ]
    markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "به ربات مانگاساز وارگ خوش آمدی!\n"
        "از منوی زیر یک گزینه انتخاب کن.",
        reply_markup=markup
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    choice = update.message.text

    if choice == "👤 شخصیت‌ها":
        answer = (
            "شخصیت اصلی: وارگ\n"
            "سن: حدود ۲۰ سال\n"
            "مو: مشکی\n"
            "چشم: خاکستری\n"
            "رتبه شروع: E\n"
            "ویژگی: آرام، باهوش و مسئولیت‌پذیر"
        )

    elif choice == "🌍 دنیای وارگ":
        answer = (
            "نام جهان: اَردان\n"
            "سبک: فانتزی تاریک، اکشن و ماجراجویی\n"
            "رتبه‌ها: E، D، C، B، A، S، SS، SS+، SSS، SSS+"
        )

    elif choice == "📖 ساخت داستان":
        answer = (
            "برای ساخت داستان، موضوع یا اتفاق موردنظرت "
            "را در یک پیام بنویس."
        )

    elif choice == "📄 وضعیت صفحات":
        answer = (
            "فصل اول وارگ شامل ۳۰ صفحه است.\n"
            "وضعیت: در حال آماده‌سازی"
        )

    elif choice == "❓ راهنما":
        answer = (
            "از دکمه‌های منو استفاده کن.\n"
            "برای شروع دوباره دستور /start را بفرست."
        )

    else:
        answer = "پیامت دریافت شد:\n" + choice

    await update.message.reply_text(answer)

def main():
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN تنظیم نشده است")

    threading.Thread(
        target=start_server,
        daemon=True
    ).start()

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
    )

    print("VARG Bot started")
    app.run_polling()

if __name__ == "__main__":
    main()
