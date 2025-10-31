import logging
from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import google.generativeai as genai

# إعداد مفتاح Gemini
genai.configure(api_key="AIzaSyCdwhCX3yCmT1hXwmgTnMGtifbMITrGGXo")

# إعداد توكن البوت
BOT_TOKEN = "8199177466:AAFWvD1X_z2aDAdvoTEt-_KtKvspbliQye0"

# إعداد اللوج
logging.basicConfig(format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO)

# تعريف الدالة الرئيسية للذكاء الاصطناعي
async def ask_gemini(prompt: str):
    try:
        model = genai.GenerativeModel("gemini-1.5-pro-latest")
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"صار خطأ 😅: {e}"

# التحقق من أن المستخدم أدمن
async def is_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    member = await update.effective_chat.get_member(update.effective_user.id)
    return member.status in ["administrator", "creator"]

# أمر طفي نفسك
async def stop_bot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await is_admin(update, context):
        await update.message.reply_text("تمام 😴 لوفي راح يطفي نفسه.")
        await context.application.stop()
    else:
        await update.message.reply_text("ها تريد تطفيني وانت مو أدمن؟ 😂")

# أمر فتح الدردشة
async def open_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await is_admin(update, context):
        await context.bot.set_chat_permissions(update.effective_chat.id, ChatPermissions(can_send_messages=True))
        await update.message.reply_text("الدردشة مفتوحة للجميع 😎")
    else:
        await update.message.reply_text("ما إلك صلاحيات تفتح الدردشة 😏")

# أمر غلق الدردشة
async def close_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await is_admin(update, context):
        await context.bot.set_chat_permissions(update.effective_chat.id, ChatPermissions(can_send_messages=False))
        await update.message.reply_text("✋ الدردشة انغلقت بأمر الأدمن.")
    else:
        await update.message.reply_text("ما إلك صلاحيات تسد الدردشة 😤")

# أمر المنشن للجميع
async def mention_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await is_admin(update, context):
        members = await context.bot.get_chat_administrators(update.effective_chat.id)
        msg = "📢 منشن للجميع:\n"
        async for member in context.bot.get_chat(update.effective_chat.id).iter_members():
            msg += f"@{member.user.username or member.user.first_name}\n"
        await update.message.reply_text(msg)
    else:
        await update.message.reply_text("إنت مو أدمن حتى تسوي منشن 😂")

# الدالة الأساسية للردود الذكية
async def chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    lang = "ar" if any("\u0600" <= c <= "\u06FF" for c in user_text) else "en"
    username = update.effective_user.first_name

    prompt = f"اكتب رد ذكي وساخر على '{user_text}' من شخصية اسمها لوفي." if lang == "ar" else f"Reply smartly and sarcastically to '{user_text}' as LOOFY."
    reply = await ask_gemini(prompt)

    await update.message.reply_text(reply or "هممم... ما فهمت قصدك 😅")

# تشغيل البوت
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("stop", stop_bot))
    app.add_handler(CommandHandler("open", open_chat))
    app.add_handler(CommandHandler("close", close_chat))
    app.add_handler(CommandHandler("mention", mention_all))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, chat))

    print("✅ لوفي اشتغل، استعد للمغامرة!☠️")
    app.run_polling()

if __name__ == "__main__":
    main()

