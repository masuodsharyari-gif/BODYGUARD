
import os
import logging
import random
from datetime import datetime

from rubpy.bot import BotClient, filters

# ==============================
# BODYGUARD | نسل یاغی
# ==============================

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("متغیر BOT_TOKEN در Render تنظیم نشده است.")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

app = BotClient(BOT_TOKEN)

BOT_NAME = "BODYGUARD | نسل یاغی"

COMMANDS = {
    "start": "شروع و راه‌اندازی ربات",
    "help": "نمایش راهنمای کامل ربات",
    "commands": "نمایش فهرست دستورات",
    "about": "معرفی ربات BODYGUARD",
    "status": "نمایش وضعیت فعالیت ربات",
    "panel": "ورود به پنل مدیریت",
    "support": "ارتباط با پشتیبانی",
    "myinfo": "نمایش اطلاعات حساب کاربر",
    "activate": "فعال‌سازی ربات توسط مالک اصلی",
    "deactivate": "غیرفعال‌سازی ربات توسط مالک اصلی",
    "owner": "مدیریت دسترسی مالک اصلی",
    "admins": "شناسایی خودکار مالک و مدیران گروه",
    "settings": "تنظیمات عمومی ربات",
    "security": "تنظیمات امنیتی گروه",
    "setchannel": "تنظیم کانال رسمی عضویت اجباری",
    "checkjoin": "بررسی عضویت در کانال رسمی",
    "antylink": "جلوگیری از ارسال لینک غیرمجاز",
    "antispam": "جلوگیری از پیام‌های اسپم",
    "antifad": "جلوگیری از تبلیغات غیرمجاز",
    "antifosh": "جلوگیری از فحاشی و توهین",
    "antirepeat": "جلوگیری از پیام‌های تکراری",
    "antibot": "جلوگیری از فعالیت ربات‌های مزاحم",
    "welcome": "تنظیم پیام خوشامدگویی",
    "goodbye": "تنظیم پیام خداحافظی",
    "joincontrol": "مدیریت ورود اعضای جدید",
    "leavecontrol": "مدیریت خروج اعضا",
    "filter": "مدیریت کلمات ممنوعه",
    "lock": "قفل امکانات گروه",
    "unlock": "بازکردن امکانات گروه",
    "warn": "اخطار به اعضای متخلف",
    "warnings": "نمایش اخطارهای کاربر",
    "resetwarn": "پاک‌کردن اخطارهای کاربر",
    "mute": "بی‌صدا کردن عضو",
    "unmute": "رفع سکوت عضو",
    "kick": "اخراج عضو از گروه",
    "ban": "مسدودسازی عضو",
    "unban": "رفع مسدودیت عضو",
    "report": "گزارش تخلف اعضا",
    "purge": "پاک‌کردن پیام‌های انتخاب‌شده",
    "games": "نمایش فهرست بازی‌ها",
    "marpele": "اجرای بازی ماروپله",
    "chess": "اجرای بازی شطرنج",
    "tic_tac_toe": "اجرای بازی دوز",
    "wordgame": "اجرای بازی حدس کلمه",
    "numbergame": "اجرای بازی حدس عدد",
    "quiz": "اجرای مسابقه اطلاعات عمومی",
    "question": "اجرای بازی پرسش و پاسخ",
    "riddle": "اجرای معما و چیستان",
    "guesswho": "اجرای بازی حدس شخصیت",
    "rps": "اجرای بازی سنگ کاغذ قیچی",
    "musicall": "اجرای بازی موزیکال کال",
    "groupgame": "اجرای مسابقات گروهی",
    "stopgame": "پایان دادن به بازی فعال",
    "nickname": "ثبت و تغییر لقب اعضا",
    "asl": "نمایش اصل اعضا",
    "magham": "تعیین و نمایش مقام اعضا",
    "rank": "نمایش رتبه کاربر",
    "top": "نمایش برترین اعضای گروه",
    "stats": "نمایش آمار گروه",
    "activity": "نمایش فعالیت اعضا",
    "profile": "نمایش پروفایل کاربر",
    "daily": "دریافت پاداش روزانه",
    "level": "نمایش سطح کاربر",
    "leaderboard": "نمایش جدول رتبه‌بندی",
    "ayat": "نمایش آیت‌الکرسی",
    "fortune": "گرفتن فال سرگرمی",
    "joke": "نمایش لطیفه",
    "fact": "نمایش دانستنی جالب",
    "time": "نمایش ساعت",
    "date": "نمایش تاریخ",
    "backup": "تهیه نسخه پشتیبان تنظیمات",
    "restore": "بازیابی تنظیمات ذخیره‌شده",
    "logs": "نمایش گزارش فعالیت ربات",
    "broadcast": "ارسال پیام همگانی توسط مالک اصلی",
}

FUN_COMMANDS = {
    "joke": [
        "چرا کامپیوتر سرما خورد؟ چون پنجره‌هاش باز بود!",
        "معلم گفت چرا دیر آمدی؟ گفت ساعت زنگ نزد؛ گفت پس چرا گوشی‌ات زنگ زد؟ گفت گوشی بیدار بود!"
    ],
    "fact": [
        "اختاپوس سه قلب دارد.",
        "عسل طبیعی در شرایط مناسب مدت بسیار طولانی سالم می‌ماند.",
        "اثر انگشت هر انسان الگوی منحصربه‌فردی دارد."
    ],
    "fortune": [
        "به‌زودی خبر خوشی می‌شنوی. با امید ادامه بده.",
        "یک فرصت تازه در راه است؛ با دقت انتخاب کن.",
        "صبوری امروز، آرامش فردا را می‌سازد."
    ],
    "riddle": [
        "آن چیست که هرچه از آن برداری بزرگ‌تر می‌شود؟\nپاسخ: چاله",
        "آن چیست که دندان دارد ولی غذا نمی‌خورد؟\nپاسخ: شانه"
    ]
}

GAME_LIST = [
    "ماروپله: /marpele",
    "شطرنج: /chess",
    "دوز: /tic_tac_toe",
    "حدس کلمه: /wordgame",
    "حدس عدد: /numbergame",
    "اطلاعات عمومی: /quiz",
    "پرسش و پاسخ: /question",
    "معما: /riddle",
    "حدس شخصیت: /guesswho",
    "سنگ کاغذ قیچی: /rps",
    "موزیکال کال: /musicall",
    "مسابقه گروهی: /groupgame"
]

IMPLEMENTED = {
    "start", "help", "commands", "about", "status",
    "games", "joke", "fact", "fortune", "riddle",
    "time", "date"
}


def get_command(text):
    if not text:
        return None

    text = text.strip().split()[0]
    text = text.lstrip("/!")

    if "@" in text:
        text = text.split("@")[0]

    return text.lower()


def get_help_text():
    return (
        "🛡 به BODYGUARD خوش آمدید\n\n"
        "برای دیدن دستورات از /commands استفاده کنید.\n"
        "برای دیدن بازی‌ها از /games استفاده کنید."
    )


def get_commands_text():
    lines = ["📋 فهرست دستورات BODYGUARD", ""]

    for command, description in COMMANDS.items():
        lines.append(f"/{command} — {description}")

    return "\n".join(lines)


@app.on_update(filters.text)
async def handle_message(client, message):
    try:
        text = getattr(message, "text", "") or ""
        command = get_command(text)

        if not command:
            return

        if command not in COMMANDS:
            return

        if command == "start":
            await message.reply(get_help_text())
            return

        if command == "help":
            await message.reply(get_help_text())
            return

        if command == "commands":
            await message.reply(get_commands_text())
            return

        if command == "about":
            await message.reply(
                "🛡 BODYGUARD | نسل یاغی\n"
                "ربات محافظت و سرگرمی گروه‌های روبیکا"
            )
            return

        if command == "status":
            await message.reply(
                "🟢 فرایند ربات فعال است.\n"
                "وضعیت اتصال به روبیکا در حال اجراست."
            )
            return

        if command == "games":
            await message.reply(
                "🎮 بازی‌های گروهی BODYGUARD\n\n" +
                "\n".join(GAME_LIST) +
                "\n\nبازی‌ها برای استفاده گروهی طراحی شده‌اند."
            )
            return

        if command in FUN_COMMANDS:
            await message.reply(random.choice(FUN_COMMANDS[command]))
            return

        if command == "time":
            await message.reply(
                "🕒 ساعت فعلی سرور: " +
                datetime.now().strftime("%H:%M:%S")
            )
            return

        if command == "date":
            await message.reply(
                "📅 تاریخ سرور: " +
                datetime.now().strftime("%Y-%m-%d")
            )
            return

        if command in IMPLEMENTED:
            return

        await message.reply(
            "⏳ دستور ثبت شده است، اما قابلیت اجرایی آن "
            "هنوز پیاده‌سازی و آزمایش نشده است."
        )

    except Exception:
        logging.exception("خطا در پردازش پیام")


if __name__ == "__main__":
    logging.info("BODYGUARD is starting...")
    app.run()
