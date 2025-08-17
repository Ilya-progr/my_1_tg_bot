import telebot
import schedule
import time
import threading
from config import TOKEN


bot = telebot.TeleBot(TOKEN)

# 1 критерий - команда -> всё, что начинается на /

@bot.message_handler(commands=['start'])
def start_command(message):
    bot.send_message(message.chat.id, 'Привет! Я - Марго, твой виртуальный помощник в повседневной жизни, используй /help, и я помогу тебе со всем разобраться)')

@bot.message_handler(commands=['help'])
def start_command(message):
    bot.send_message(message.chat.id, 'Вот что я умею: \n /set секунды - поставить таймер')
                     
# 2 критерий - тип общения -> 'text', 'audio', 'document', 'photo' и т.д.

@bot.message_handler(content_types=['sticker'])
def start_command(message):
    bot.reply_to(message, 'Классный стикер!')

# 3 критерий - собственный критерий

@bot.message_handler(func=lambda message: message.text.startswith('Привет'))
def start_command(message):
    bot.send_message(message.chat.id, 'Привет привет!')

@bot.message_handler(commands=['da'])
def beep(chat_id) -> None:
    """Send the beep message."""
    bot.send_message(chat_id, text='Время вышло!')
    return schedule.CancelJob


@bot.message_handler(commands=['set'])
def set_timer(message):
    args = message.text.split()
    if len(args) > 1 and args[1].isdigit():
        bot.reply_to(message, 'Таймер запущен')
        sec = int(args[1])
        schedule.every(sec).seconds.do(beep, message.chat.id).tag(message.chat.id)
    else:
        bot.reply_to(message, 'Ошибка! Чтобы поставить таймер используйте /set секунды')


@bot.message_handler(commands=['unset'])
def unset_timer(message):
    schedule.clear(message.chat.id)


if __name__ == '__main__':
    threading.Thread(target=bot.infinity_polling, name='bot_infinity_polling', daemon=True).start()
    while True:
        schedule.run_pending()
        time.sleep(1)