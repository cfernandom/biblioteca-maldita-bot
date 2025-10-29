# 🤖 Bot Biblioteca Maldita

Bot de Telegram que presenta preguntas de cultura general con temática de terror. Los usuarios pueden ganar "velas del conocimiento" respondiendo correctamente.

## 🚀 Instalación y Configuración

### Prerrequisitos
- Python 3.8 o superior
- Cuenta de Telegram y bot creado con @BotFather
- API Key de OpenAI

### Configuración Rápida

1. **Clonar/Descargar el proyecto**
   ```bash
   cd biblioteca-maldita-bot
   ```

2. **Ejecutar configuración automática**
   ```bash
   chmod +x setup.sh
   ./setup.sh
   ```

3. **Configurar tokens**
   ```bash
   nano .env
   ```

   Edita el archivo `.env` con tus tokens:
   ```
   BOT_TOKEN=tu_token_real_aqui
   OPENAI_API_KEY=tu_api_key_real_aqui
   ```

4. **Ejecutar el bot**
   ```bash
   chmod +x run.sh
   ./run.sh
   ```

### Configuración Manual

Si prefieres configurar manualmente:

```bash
# Crear entorno virtual
python3 -m venv venv

# Activar entorno virtual
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar variables de entorno
cp .env.example .env
# Edita .env con tus tokens

# Ejecutar bot
python src/bot.py
```

## 🎮 Uso del Bot

### Comandos disponibles:
- `/start` - Inicializar el bot
- `/biblioteca` - Recibir una pregunta
- `/velas` - Ver tu puntuación actual

### Flujo del juego:
1. El usuario ejecuta `/start` para comenzar
2. Usa `/biblioteca` para recibir preguntas
3. Responde directamente con texto
4. Gana velas por respuestas correctas
5. Puede continuar respondiendo más preguntas

## 📁 Estructura del Proyecto

```
biblioteca-maldita-bot/
├── src/
│   └── bot.py              # Código principal del bot
├── config/
│   └── load_env.py         # Utilidad para cargar variables de entorno
├── data/                   # Datos de usuarios (se crea automáticamente)
│   └── biblioteca_users.json
├── requirements.txt        # Dependencias de Python
├── .env.example           # Plantilla de configuración
├── .env                   # Tu configuración (no incluir en git)
├── setup.sh              # Script de configuración
├── run.sh                # Script de ejecución
└── README.md             # Este archivo
```

## 🔧 Funcionalidades

- **Preguntas estáticas**: Base de datos inicial de preguntas
- **Generación dinámica**: Usa OpenAI para crear nuevas preguntas
- **Persistencia**: Guarda progreso de usuarios en archivo JSON
- **Evaluación inteligente**: Comparación flexible de respuestas
- **Temática de terror**: Mensajes con humor oscuro

## 🛠️ Desarrollo

### Agregar nuevas preguntas:
Edita la lista `QUESTIONS` en [`src/bot.py`](src/bot.py)

### Modificar mensajes:
Edita las variables `MSG_*` en [`src/bot.py`](src/bot.py)

### Logs:
El bot genera logs en la consola para debugging.

## 📝 Notas

- Los datos de usuarios se guardan en `data/biblioteca_users.json`
- El bot usa OpenAI GPT-4o-mini para generar preguntas dinámicas
- Las respuestas se evalúan con similitud de texto (70% de coincidencia)
- Adaptado desde Google Colab para ejecución local

## 🔒 Seguridad

- **NO** incluyas el archivo `.env` en control de versiones
- Mantén seguros tus tokens de Telegram y OpenAI
- El archivo `.env.example` es solo una plantilla