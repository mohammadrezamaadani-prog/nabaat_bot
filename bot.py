from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
import os

# توکن رو از Railway به صورت متغیر محیطی می‌گیریم
TOKEN = 8385765234:AAFIBpEFMML7JAVxjW_wKthZs4GnBqvxcXM

# آیدی کانال
CHANNEL_ID = "@nabaatmagazine001"

# فایل‌ها بر اساس گروه سنی
FILES = {
    "1_3": "file_1_3.pdf",
    "3_6": "file_3_6.pdf",
    "6_8": "file_6_8.pdf",
    "8_12": "file_8_12.pdf"
}

# پیام خوش‌آمد و بررسی عضویت
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("✅ من عضو شدم", callback_data="check_membership")]
    ]
    await update.message.reply_text(
        f"سلام به ربات نی‌نی نبات خوش اومدی 🌸\n\n"
        f"برای دریافت فایل رایگان، اول عضو کانال زیر شو:\n{CHANNEL_ID}\n\n"
        f"وقتی عضو شدی، روی دکمه زیر بزن 👇",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

# بررسی عضویت در کانال
async def check_membership(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    member = await context.bot.get_chat_member(chat_id=CHANNEL_ID, user_id=user_id)

    if member.status in ["member", "administrator", "creator"]:
        keyboard = [
            [
                InlineKeyboardButton("🍼 ۱ تا ۳ سال", callback_data="age_1_3"),
                InlineKeyboardButton("👶 ۳ تا ۶ سال", callback_data="age_3_6")
            ],
            [
                InlineKeyboardButton("👧 ۶ تا ۸ سال", callback_data="age_6_8"),
                InlineKeyboardButton("🧒 ۸ تا ۱۲ سال", callback_data="age_8_12")
            ]
        ]
        await query.edit_message_text(
            "✅ عضویت شما تأیید شد!\nلطفاً گروه سنی فرزندتان را انتخاب کنید 👇",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
    else:
        await query.edit_message_text("❌ هنوز عضو کانال نشدی!\nاول عضو شو و بعد دوباره تلاش کن.")

# ارسال فایل بر اساس گروه سنی
async def send_file(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    data = query.data

    age_key = data.replace("age_", "")  # مثلاً 1_3 یا 6_8
    file_path = FILES.get(age_key)

    if file_path and os.path.exists(file_path):
        await context.bot.send_document(chat_id=query.message.chat.id, document=open(file_path, "rb"))
        await query.edit_message_text("✅ فایل برات ارسال شد. ممنون که با ما هستی 💚")
    else:
        await query.edit_message_text("متأسفم، فایل مربوطه پیدا نشد.")

# اجرای ربات
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(check_membership, pattern="check_membership"))
app.add_handler(CallbackQueryHandler(send_file, pattern="age_"))

print("🤖 ربات در حال اجراست...")
app.run_polling()