#!/usr/bin/env python3
"""
Bot de Telegram: Biblioteca Maldita
Adaptado de Google Colab para ejecución local
"""

import json
import random
import difflib
import os
import logging
from pathlib import Path
from telegram import Update, ReplyKeyboardMarkup, constants
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackContext, filters
from openai import OpenAI

# Configurar logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Configuración desde variables de entorno
BOT_TOKEN = os.getenv('BOT_TOKEN')
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN no encontrado en las variables de entorno")
if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY no encontrado en las variables de entorno")

# Configurar rutas
BASE_DIR = Path(__file__).parent.parent
DATA_DIR = BASE_DIR / 'data'
DATA_DIR.mkdir(exist_ok=True)
USERS_FILE = DATA_DIR / 'biblioteca_users.json'

# Cliente OpenAI
client = OpenAI(api_key=OPENAI_API_KEY)

# Preguntas iniciales
QUESTIONS = [
    {"q": "¿Qué órgano bombea la sangre por todo el cuerpo?", "a": "corazon"},
    {"q": "¿Quién descubrió América en 1492?", "a": "cristóbal colón"},
    {"q": "¿Cuánto es 7 x 8?", "a": "56"},
    {"q": "¿Cuál es el planeta conocido como el planeta rojo?", "a": "marte"},
    {"q": "¿Cuál es la capital de Francia?", "a": "paris"},
    {"q": "¿Cuántos segundos hay en un minuto?", "a": "60"},
    {"q": "¿Cuál es el gas que respiramos para vivir?", "a": "oxigeno"},
    {"q": "¿Quién escribió 'Don Quijote de la Mancha'?", "a": "miguel de cervantes"},
    {"q": "¿Cuántos continents hay en el mundo (respuesta en número)?", "a": "7"},
    {"q": "¿Cuál es el idioma que se habla en Brasil?", "a": "portugues"}
]

# Mensajes del bot
MSG_START = (
    "<b>Bienvenido a Aulas del Más Allá</b> \n"
    "El conocimiento puede salvarte… o condenarte. Responde con cuidado, mortal. 😈📚"
)

MSG_INTRO = (
    "Has entrado en la <b>Biblioteca Maldita</b>. \n"
    "Cada respuesta correcta te otorga una <b>Vela del Conocimiento</b> 🕯️."
)

MSG_CORRECT = [
    "Mmm… interesante, mortal. Tal vez tu cerebro aún sirva para algo 😏🧠",
    "Correcto. Has encendido una vela. No la soples. Podrías llamar la atención de algo. 🕯️",
    "Acertaste… No garantizamos que tu alma quede intacta. Pero mereces una vela."
]

MSG_INCORRECT = [
    "JAJA… un espíritu vengativo ha sido liberado gracias a tu ignorancia 👻💀",
    "Incorrecto. Te has ganado una mirada escalofriante desde las estanterías.",
    "Fallaste. La biblioteca toma nota, y las sombras aplauden."
]


def load_users():
    """Cargar datos de usuarios desde archivo JSON"""
    if not USERS_FILE.exists():
        return {}
    try:
        with open(USERS_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}


def save_users(users):
    """Guardar datos de usuarios en archivo JSON"""
    with open(USERS_FILE, 'w', encoding='utf-8') as f:
        json.dump(users, f, ensure_ascii=False, indent=2)


def generate_question():
    """Generar pregunta usando OpenAI"""
    prompt = (
        "Genera una pregunta de cultura general básica y accesible. "
        "La pregunta debe ser educativa y apropiada para todo público. "
        "Temas válidos: ciencias básicas, geografía, historia mundial, literatura clásica, "
        "matemáticas básicas, deportes populares, o conocimiento general. "
        "La respuesta debe ser una palabra o frase corta sin artículos. "
        "Evita preguntas muy específicas o de nicho. "
        "Formato JSON exacto: {\"q\": \"pregunta\", \"a\": \"respuesta_simple\"}. "
        "Ejemplo: {\"q\": \"¿Cuál es la capital de España?\", \"a\": \"madrid\"}"
    )
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )
        raw = response.choices[0].message.content.strip()
        data = json.loads(raw)
        return data
    except Exception as e:
        logger.error(f"Error generando pregunta con GPT: {e}")
        return {"q": "¿Cuánto es 2 + 2?", "a": "4"}


def choose_question_for_user(user_id):
    """Seleccionar pregunta aleatoria para el usuario"""
    users = load_users()
    uid = str(user_id)

    # Asegurar que el usuario existe
    if uid not in users:
        users[uid] = {'velas': 0, 'current_q': None}

    q_idx = random.randint(0, len(QUESTIONS) - 1)
    users[uid]['current_q'] = q_idx
    save_users(users)
    return QUESTIONS[q_idx]['q']


def evaluate_answer(user_answer, correct_answer):
    """Evaluar si la respuesta del usuario es correcta"""
    ua = ''.join(ch for ch in user_answer.lower() if ch.isalnum() or ch.isspace())
    ca = ''.join(ch for ch in correct_answer.lower() if ch.isalnum() or ch.isspace())

    if ca.isdigit():
        return ua.strip() == ca

    ratio = difflib.SequenceMatcher(None, ua, ca).ratio()
    return ratio >= 0.7


async def start(update: Update, context: CallbackContext):
    """Handler para el comando /start"""
    user = update.effective_user
    users = load_users()

    if str(user.id) not in users:
        users[str(user.id)] = {'velas': 0, 'current_q': None}
        save_users(users)

    keyboard = [['/biblioteca']]
    reply_markup = ReplyKeyboardMarkup(keyboard, one_time_keyboard=False, resize_keyboard=True)

    await update.message.reply_text(MSG_START, parse_mode=constants.ParseMode.HTML)
    await update.message.reply_text(MSG_INTRO, parse_mode=constants.ParseMode.HTML, reply_markup=reply_markup)


async def biblioteca(update: Update, context: CallbackContext):
    """Handler para el comando /biblioteca"""
    user = update.effective_user
    users = load_users()

    if str(user.id) not in users:
        users[str(user.id)] = {'velas': 0, 'current_q': None}
        save_users(users)

    # Imagen introductoria
    img_url = 'https://images.unsplash.com/photo-1512820790803-83ca734da794'
    try:
        await update.message.reply_photo(photo=img_url, caption='La Biblioteca Maldita... responde si te atreves.')
    except Exception as e:
        logger.warning(f"No se pudo enviar la imagen: {e}")
        await update.message.reply_text('La Biblioteca Maldita aparece ante ti... (imaginá la imagen)')

    q_text = choose_question_for_user(user.id)
    await update.message.reply_text(f'Pregunta: {q_text}\n\nResponde escribiendo tu respuesta directamente.')


async def handle_message(update: Update, context: CallbackContext):
    """Handler para mensajes de texto"""
    user = update.effective_user
    users = load_users()
    uid = str(user.id)

    if uid not in users:
        users[uid] = {'velas': 0, 'current_q': None}
        save_users(users)

    if users[uid]['current_q'] is None:
        await update.message.reply_text('Escribe /biblioteca para recibir una pregunta.')
        return

    current_q = users[uid]['current_q']
    user_answer = update.message.text

    # Determinar si es pregunta estática (índice) o dinámica (diccionario)
    if isinstance(current_q, int):
        # Pregunta estática
        correct_ans = QUESTIONS[current_q]['a']
    elif isinstance(current_q, dict):
        # Pregunta dinámica
        correct_ans = current_q['a']
    else:
        logger.error(f"Tipo de pregunta no válido: {type(current_q)}")
        await update.message.reply_text('Error interno. Usa /biblioteca para una nueva pregunta.')
        users[uid]['current_q'] = None
        save_users(users)
        return

    if evaluate_answer(user_answer, correct_ans):
        # Respuesta correcta
        users[uid]['velas'] += 1
        reply = random.choice(MSG_CORRECT)
        reply += f"\n\nTienes ahora {users[uid]['velas']} vela(s) del conocimiento."

        # Generar nueva pregunta automáticamente
        new_q = generate_question()
        users[uid]['current_q'] = new_q
        save_users(users)

        reply += f"\n\nNueva pregunta: {new_q['q']}"
        await update.message.reply_text(reply)
    else:
        # Respuesta incorrecta
        reply = random.choice(MSG_INCORRECT)
        reply += f"\n\n <b>Respuesta correcta:</b> {correct_ans}"
        users[uid]['current_q'] = None
        save_users(users)

        reply += "\n\nNo te rindas. Intenta otra pregunta con /biblioteca"
        await update.message.reply_text(reply, parse_mode=constants.ParseMode.HTML)


async def status(update: Update, context: CallbackContext):
    """Handler para el comando /velas"""
    user = update.effective_user
    users = load_users()
    uid = str(user.id)

    if uid not in users:
        await update.message.reply_text('Aún no tienes velas. Usa /biblioteca para empezar.')
        return

    v = users[uid]['velas']
    await update.message.reply_text(f'Tienes {v} vela(s) del conocimiento. ¡Sigue coleccionando!')


def main():
    """Función principal para ejecutar el bot"""
    logger.info("Iniciando bot...")

    application = Application.builder().token(BOT_TOKEN).build()

    # Agregar handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(CommandHandler('biblioteca', biblioteca))
    application.add_handler(CommandHandler('velas', status))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    logger.info("Bot iniciado correctamente. Presiona Ctrl+C para detener.")

    # Ejecutar el bot
    application.run_polling(poll_interval=1)


if __name__ == '__main__':
    main()