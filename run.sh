#!/bin/bash

# Script para ejecutar el Bot Biblioteca Maldita

set -e

echo "🚀 Iniciando Bot Biblioteca Maldita..."

# Verificar que existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "❌ Entorno virtual no encontrado"
    echo "   Ejecuta primero: ./setup.sh"
    exit 1
fi

# Verificar que existe el archivo .env
if [ ! -f ".env" ]; then
    echo "❌ Archivo .env no encontrado"
    echo "   Copia .env.example a .env y configura tus tokens"
    exit 1
fi

# Activar entorno virtual
echo "🔌 Activando entorno virtual..."
source venv/bin/activate

# Cargar variables de entorno
echo "🔑 Cargando configuración..."
export $(cat .env | grep -v '^#' | xargs)

# Verificar que las variables están configuradas
if [ -z "$BOT_TOKEN" ] || [ "$BOT_TOKEN" = "tu_token_del_bot_aqui" ]; then
    echo "❌ BOT_TOKEN no configurado en .env"
    exit 1
fi

if [ -z "$OPENAI_API_KEY" ] || [ "$OPENAI_API_KEY" = "tu_api_key_de_openai_aqui" ]; then
    echo "❌ OPENAI_API_KEY no configurado en .env"
    exit 1
fi

# Ejecutar el bot
echo "🤖 Ejecutando bot..."
python src/bot.py