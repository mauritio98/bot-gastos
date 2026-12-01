import csv
import os
from dotenv import load_dotenv
from telegram.ext import ApplicationBuilder, CommandHandler
from datetime import datetime

# Lee el archivo .env y carga TELEGRAM_TOKEN como variable de entorno
load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")


# Se ejecuta cuando alguien envía /start
async def start(update, context):
    await update.message.reply_text("hola")

# Se ejecuta cuando alguien envía /gasto 
async def gasto(update, context):
    try:
        importe = float(context.args[0])  # Obtiene el primer argumento después del comando
        categoria = context.args[1]  # Obtiene el segundo argumento después del comando
        with open("gastos.csv", "a", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow([datetime.now().strftime("%Y-%m-%d %H:%M"), importe, categoria])
        await update.message.reply_text(f"Apuntado: {importe} € en {categoria}")
        #print(f"Gasto registrado: Importe = {importe}, Categoria = {categoria}")
    except (IndexError, ValueError):
        await update.message.reply_text("Uso /gasto 12.50 comida")

async def resumen(update, context):
    total = 0.0
    with open("gastos.csv", "r", encoding="utf-8") as archivo:
        lector = csv.reader(archivo)
        for fila in lector:
            total += float(fila[1])  # Suma el importe de cada fila
    await update.message.reply_text(f"Total gastado: {total} €")

# Crea la aplicación, registra el comando y escucha mensajes
app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("gasto", gasto))
app.add_handler(CommandHandler("resumen", resumen))
app.run_polling()
