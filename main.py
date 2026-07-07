from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = "توکن_بات_فادرت_رو_اینجا_بذار"

GUNS = {
    "🔫 AK-47": "📋 AK-47 Gunsmith\n\n🔩 Muzzle: Compensator\n🪖 Barrel: 20 Spetsnaz\n📦 Stock: KGB Skeletal\n✋ Grip: Spetsnaz Grip\n🔋 Mag: 40 Round",
    "🔫 MP5": "📋 MP5 Gunsmith\n\n🔩 Muzzle: Monolithic Suppressor\n🪖 Barrel: Subsonic\n📦 Stock: FTAC Collapsible\n✋ Grip: Stippled Grip\n🔋 Mag: 45 Round",
    "🔫 M4A1": "📋 M4A1 Gunsmith\n\n🔩 Muzzle: Monolithic Suppressor\n🪖 Barrel: Stock M16\n📦 Stock: M16 Grenadier\n✋ Grip: Commando Foregrip\n🔋 Mag: 60 Round",
    "🔫 Fennec": "📋 Fennec Gunsmith\n\n🔩 Muzzle: Monolithic Suppressor\n🪖 Barrel: ZLR Deadfall\n📦 Stock: Forge Tac\n✋ Grip: Stippled Grip\n🔋 Mag: 40 Round",
    "🔫 DR-H": "📋 DR-H Gunsmith\n\n🔩 Muzzle: Monolithic Suppressor\n🪖 Barrel: OWC Marksman\n📦 Stock: No Stock\n✋ Grip: Ranger Foregrip\n🔋 Mag: 30 Round",
}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [[InlineKeyboardButton(gun, callback_data=gun)] for gun in GUNS]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("🎮 سلام! یه گان انتخاب کن تا بهترین Gunsmith رو بگیری:", reply_markup=reply_markup)

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    gun = query.data
    await query.edit_message_text(text=GUNS[gun])

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
print("ربات روشنه! ✅")
app.run_polling()
