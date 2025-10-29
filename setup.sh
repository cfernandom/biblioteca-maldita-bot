#!/bin/bash

# Script de configuración para el Bot Biblioteca Maldita
# Crea entorno virtual e instala dependencias

set -e  # Salir si hay errores

echo "🔧 Configurando Bot Biblioteca Maldita..."

# Verificar que estamos en el directorio correcto
if [ ! -f "requirements.txt" ]; then
    echo "❌ Error: No se encontró requirements.txt"
    echo "   Ejecuta este script desde el directorio raíz del proyecto"
    exit 1
fi

# Crear entorno virtual si no existe
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
else
    echo "✅ Entorno virtual ya existe"
fi

# Activar entorno virtual
echo "🔌 Activando entorno virtual..."
source venv/bin/activate

# Actualizar pip
echo "⬆️  Actualizando pip..."
pip install --upgrade pip

# Instalar dependencias
echo "📚 Instalando dependencias..."
pip install -r requirements.txt

# Verificar si existe archivo .env
if [ ! -f ".env" ]; then
    echo "⚠️  Archivo .env no encontrado"
    echo "📋 Copiando .env.example a .env..."
    cp .env.example .env
    echo ""
    echo "🔑 IMPORTANTE: Edita el archivo .env y configura tus tokens:"
    echo "   - BOT_TOKEN: Token de tu bot de Telegram"
    echo "   - OPENAI_API_KEY: Tu API key de OpenAI"
    echo ""
    echo "📝 Ejecuta: nano .env"
else
    echo "✅ Archivo .env encontrado"
fi

echo ""
echo "✅ Configuración completada!"
echo ""
echo "📋 Próximos pasos:"
echo "   1. Configura tus tokens en el archivo .env"
echo "   2. Ejecuta: ./run.sh"
echo "   O manualmente:"
echo "   2. source venv/bin/activate"
echo "   3. python src/bot.py"