import os
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ConversationHandler, filters, ContextTypes

TOKEN = os.environ.get("BOT_TOKEN")

ASK_NAME, ASK_BUDGET, ASK_INTEREST, ASK_TIMELINE = range(4)

async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hi! 👋 I help with property inquiries in Dubai.\nWhat's your name?"
    )
    return ASK_NAME

async def get_name(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["name"] = update.message.text
    await update.message.reply_text("Thanks. What's your approximate budget in AED?")
    return ASK_BUDGET

async def get_budget(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["budget"] = update.message.text
    await update.message.reply_text("Is this for investment or personal use?")
    return ASK_INTEREST

async def get_interest(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["interest"] = update.message.text
    await update.message.reply_text("What's your timeline? (e.g. 2 months)")
    return ASK_TIMELINE

async def get_timeline(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    ctx.user_data["timeline"] = update.message.text
    d = ctx.user_data
    await update.message.reply_text(
        "Perfect ✅\n"
        f"Name: {d.get('name')}\n"
        f"Budget: {d.get('budget')} AED\n"
        f"Interest: {d.get('interest')}\n"
        f"Timeline: {d.get('timeline')}\n\n"
        "Our agent will contact you shortly."
    )
    return ConversationHandler.END

async def cancel(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Cancelled. Send /start anytime.")
    return ConversationHandler.END

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    conv = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            ASK_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_name)],
            ASK_BUDGET: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_budget)],
            ASK_INTEREST: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_interest)],
            ASK_TIMELINE: [MessageHandler(filters.TEXT & ~filters.COMMAND, get_timeline)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(conv)
    print("Bot is running...")
    app.run_polling()
