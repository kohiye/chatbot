import logging
from datetime import datetime
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters, TypeHandler
import requests

import api_test

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# start, help, current, forecast, astro


def log_message(sender, user_id, message):
    with open(f"logs/{user_id}.log", 'a') as file:
        file.write(f"'{sender}' at {datetime.now()}: " + message + '\n')

async def send_message(update: Update, context: ContextTypes.DEFAULT_TYPE, content, type='text', *args, **kwargs):
    log_message('bot', update.effective_user.id, content)
    if type == 'text':
        await context.bot.send_message(chat_id=update.effective_chat.id, text=content, *args, **kwargs)
    if type == 'image':
        await context.bot.send_photo(chat_id=update.effective_chat.id, photo=content)

async def logger(update: Update, context: ContextTypes.DEFAULT_TYPE):
    log_message(update.effective_user.full_name, update.effective_user.id, update.message.text)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_message(update, context, content="hallo")

async def astro(update: Update, context: ContextTypes.DEFAULT_TYPE):
    loc = api_test.geocode(' '.join(context.args))
    url = api_test.IMAGE_PRE + f"lon={loc[1]}&lat={loc[0]}" + api_test.IMAGE_POST
    await send_message(update, context, content=url, type='image')

async def current(update: Update, context: ContextTypes.DEFAULT_TYPE):
    loc = api_test.geocode(' '.join(context.args))
    await send_message(update, context, content=api_test.fetch_current(loc))

async def forecast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    loc = api_test.geocode(' '.join(context.args))
    url = api_test.FORECAST_PRE + f"lon={loc[1]}&lat={loc[0]}" + api_test.FORECAST_POST
    await send_message(update, context, content=url, type='image')

async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await send_message(update, context, content="")

async def unknown(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.bot.send_message(parse_mode='markdown')
    await send_message(update, context, content="Tut mir leid, ich kenne diesen Befehl nicht.")


if __name__ == '__main__':
    application = ApplicationBuilder().token('8093657612:AAHKDFoVvbaFYip6lY9XtIJYFfbTu9cm5YQ').build()

    log_handler = TypeHandler(Update, logger)
    application.add_handler(log_handler, -1)

    start_handler = CommandHandler('start', start)
    astro_handler = CommandHandler('astro', astro)
    forecast_handler = CommandHandler('forecast', forecast)
    current_handler = CommandHandler('current', current)
    unknown_handler = MessageHandler(filters.COMMAND, unknown)

    application.add_handler(start_handler)
    application.add_handler(astro_handler)
    application.add_handler(current_handler)
    application.add_handler(forecast_handler)

    application.add_handler(unknown_handler)

    application.run_polling()
