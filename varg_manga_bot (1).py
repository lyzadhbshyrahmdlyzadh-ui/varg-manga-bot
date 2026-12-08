import os
import json
import logging
from pathlib import Path
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
DATA_FILE = Path("varg_data.json")

logging.basicConfig(level=logging.INFO)

MENU = ReplyKeyboardMarkup(
    [
        ["📖 ساخت داستان", "👤 شخصیت‌ها"],
        ["🌍 دنیای وارگ", "📄 وضعیت صفحات"],
        ["❓ راهنما"],
    ],
    resize_keyboard=True
)

WORLD_INFO = """نام دنیا: اَردان (Ardan)
ژانر: فانتزی تاریک، اکشن، ماجراجویی، رازآلود و درام.
فضا: جهان قرون‌وسطایی با شهرهای سنگی، روستاها، قلعه‌ها، خاندان‌ها، جادو، هیولاها و قهرمانان رتبه‌بندی‌شده.
رتبه‌های قهرمانی: E، D، C، B، A، S، SS، SS+، SSS، SSS+."""

CHARACTERS = """وارگ: مرد حدود ۲۰ ساله، موهای مشکی نامرتب، چشم خاکستری، چهره آرام و جدی، لباس تیره ساده. کم‌حرف، صبور، باهوش و مسئولیت‌پذیر.
وضعیت اقتصادی وارگ: B (متوسط رو به پایین).
رتبه قهرمانی وارگ در آزمون: E؛ در آغاز داستان موهبت خاصی ندارد.
مادر وارگ: مهربان، دلسوز و آرام.
پنج قهرمان برتر:
آرسن (SS)، آخرین داور؛ کنترل و فشرده‌سازی انرژی.
سرایا (S)، بانوی زمستان؛ کنترل یخ.
کین (S)، گرگ سرخ؛ افزایش قدرت و سرعت.
لوسیان (S)، جادوگر خاموش؛ دست‌کاری میدان انرژی.
الیرا (S)، تیغه نقره‌ای؛ شمشیرزنی و سرعت.
سیستم مخفی فقط برای وارگ قابل مشاهده است."""

HELP = """به ربات وارگ مانگاساز خوش آمدی.
این نسخه اولیه منوی فارسی و اطلاعات پروژه را نگه می‌دارد.
برای تولید متن با هوش مصنوعی و ساخت تصویر، در مرحله بعد باید سرویس هوش مصنوعی را وصل کنیم.
توکن تلگرام را در گفت‌وگو برای هیچ‌کس نفرست."""

def load_data():
    if DATA_FILE.exists():
        try:
            return json.loads(DATA_FILE.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {"pages": {}, "notes": []}

def save_data(data):
    DATA_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "سلام! من دستیار پروژه مانگای وارگ هستم. از منو یک بخش را انتخاب کن.",
        reply_markup=MENU
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (update.message.text or "").strip()
    if msg == "🌍 دنیای وارگ":
        await update.message.reply_text(WORLD_INFO, reply_markup=MENU)
    elif msg == "👤 شخصیت‌ها":
        await update.message.reply_text(CHARACTERS, reply_markup=MENU)
    elif msg == "📖 ساخت داستان":
        await update.message.reply_text(
            "شماره صفحه‌ای را که می‌خواهی برایش متن آماده کنیم بفرست (۱ تا ۳۰).\n"
            "توجه: در این نسخه هنوز تولید خودکار با هوش مصنوعی فعال نشده است.",
            reply_markup=MENU
        )
        context.user_data["waiting_page"] = True
    elif msg == "📄 وضعیت صفحات":
        data = load_data()
        done = sorted(data["pages"].keys(), key=lambda x: int(x))
        await update.message.reply_text(
            "صفحه‌های ثبت‌شده: " + (", ".join(done) if done else "هنوز صفحه‌ای ثبت نشده است."),
            reply_markup=MENU
        )
    elif msg == "❓ راهنما":
        await update.message.reply_text(HELP, reply_markup=MENU)
    elif context.user_data.get("waiting_page"):
        try:
            n = int(msg)
            if not 1 <= n <= 30:
                raise ValueError
            context.user_data["waiting_page"] = False
            context.user_data["page_number"] = n
            await update.message.reply_text(
                f"صفحه {n} انتخاب شد. حالا خلاصه اتفاقی را که می‌خواهی در این صفحه رخ دهد بنویس. "
                "این متن فعلاً ذخیره نمی‌شود تا در مرحله بعد بخش هوش مصنوعی و ذخیره‌سازی کامل را وصل کنیم.",
                reply_markup=MENU
            )
            context.user_data["waiting_page_summary"] = True
        except ValueError:
            await update.message.reply_text("لطفاً فقط یک عدد بین ۱ تا ۳۰ بفرست.")
    elif context.user_data.get("waiting_page_summary"):
        n = context.user_data.get("page_number", 1)
        data = load_data()
        data["pages"][str(n)] = msg
        save_data(data)
        context.user_data["waiting_page_summary"] = False
        await update.message.reply_text(
            f"خلاصه صفحه {n} ذخیره شد. در نسخه بعدی آن را به متن مانگا و قاب‌ها تبدیل می‌کنیم.",
            reply_markup=MENU
        )
    else:
        await update.message.reply_text(
            "از دکمه‌های منو استفاده کن یا /start را بزن.",
            reply_markup=MENU
        )

def main():
    if not TOKEN:
        raise RuntimeError("متغیر TELEGRAM_BOT_TOKEN تنظیم نشده است.")
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()

if __name__ == "__main__":
    main()
