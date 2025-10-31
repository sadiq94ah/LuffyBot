import logging
import asyncio
import google.generativeai as genai
from telegram import Update, ChatPermissions
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

# ---------------- إعدادات اللوج ----------------
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)

# ---------------- إعداد مفتاح Gemini ----------------
GEMINI_API_KEY = "AIzaSyCdwhCX3yCmT1hXwmgTnMGtifbMITrGGXo"
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel("gemini-2.5-pro")


# ---------------- أوامر لوفي ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(f"☠️ أهلاً {user.first_name}! لوفي حاضر للمغامرة ⚔️")

async def close_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    member = await chat.get_member(update.effective_user.id)
    if member.status in ["administrator", "creator"]:
        await chat.set_permissions(ChatPermissions(can_send_messages=False))
        await update.message.reply_text("🚫 تم إغلاق الدردشة من قبل الأدمن.")
    else:
        await update.message.reply_text("❌ فقط الأدمن يقدر يسد الدردشة!")

async def open_chat(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    member = await chat.get_member(update.effective_user.id)
    if member.status in ["administrator", "creator"]:
        await chat.set_permissions(ChatPermissions(can_send_messages=True))
        await update.message.reply_text("✅ تم فتح الدردشة مجددًا.")
    else:
        await update.message.reply_text("❌ فقط الأدمن يقدر يفتح الدردشة!")

async def mention_all(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat = update.effective_chat
    member = await chat.get_member(update.effective_user.id)
    if member.status not in ["administrator", "creator"]:
        await update.message.reply_text("❌ فقط الأدمن يقدر يستخدم هذا الأمر.")
        return

    admins = await chat.get_administrators()
    mentions = " ".join([f"@{a.user.username}" for a in admins if a.user.username])
    await update.message.reply_text(f"📣 نداء للجميع:\n{mentions}")

# ---------------- ذكاء لوفي (Gemini AI) ----------------
async def ai_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        response = model.generate_content(f"الرد بصوت لوفي وبأسلوب قرصان: {user_text}")
        await update.message.reply_text(response.text)
    except Exception as e:
        await update.message.reply_text("⚠️ صار خطأ أثناء الاتصال بالذكاء الاصطناعي.")
        print(e)

# ---------------- التشغيل ----------------
async def main():
    app = ApplicationBuilder().token("8199177466:AAFWvD1X_z2aDAdvoTEt-_KtKvspbliQye0").build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("close", close_chat))
    app.add_handler(CommandHandler("open", open_chat))
    app.add_handler(CommandHandler("mentionall", mention_all))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, ai_reply))

    print("✅ لوفي اشتغل، ومعاه ذكاء جمناي! ☠️🤖")
    await app.run_polling()

if __name__ == "__main__":
    import nest_asyncio
    nest_asyncio.apply()
    asyncio.get_event_loop().run_until_complete(main())
