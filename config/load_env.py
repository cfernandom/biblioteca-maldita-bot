#!/usr/bin/env python3
"""
Utilidad para cargar variables de entorno desde archivo .env
"""

import os
from pathlib import Path


def load_env_file(env_path=None):
    """
    Cargar variables de entorno desde archivo .env
    """
    if env_path is None:
        env_path = Path(__file__).parent.parent / '.env'

    if not env_path.exists():
        print(f"⚠️  Archivo .env no encontrado en: {env_path}")
        print("   Copia .env.example a .env y configura tus tokens")
        return False

    try:
        with open(env_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#') and '=' in line:
                    key, value = line.split('=', 1)
                    os.environ[key.strip()] = value.strip()

        print(f"✅ Variables de entorno cargadas desde: {env_path}")
        return True
    except Exception as e:
        print(f"❌ Error cargando archivo .env: {e}")
        return False


if __name__ == '__main__':
    load_env_file()