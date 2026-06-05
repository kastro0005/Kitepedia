# Kitepedia Telegram Bot (Python)

Asistente tecnico de kitesurf y foil para diagnostico rapido en playa usando botones de Telegram.

## Requisitos

- Python 3.11+
- Token de bot de Telegram (BotFather)

## Setup rapido

1. Crear entorno virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:

```powershell
pip install -r requirements.txt
```

3. Configurar token:

- Copia `.env.example` a `.env`
- Define `TELEGRAM_BOT_TOKEN`

4. Ejecutar bot:

```powershell
python src/main.py
```

## Estructura

- `src/main.py`: entrypoint.
- `src/bot/app.py`: configuracion de app y registro de handlers.
- `src/bot/handlers.py`: handlers de comandos y callbacks.
- `src/bot/content.py`: idioma de usuario y localizacion de nodos.
- `src/bot/ui.py`: teclado inline.
- `data/menus.json`: base de conocimiento y arbol de navegacion ES/EN.
- `PRD-Telegram-Bot-Kitepedia.md`: especificacion funcional y tecnica.

## Comportamiento clave

- `/start` abre menu raiz.
- `/lang es` o `/lang en` cambia idioma por usuario.
- Navegacion por `InlineKeyboard`.
- Fallback automatico a inicio si llega callback invalido.
- Alerta critica implementada para incompatibilidad `Low V` con cometa `High V`.
