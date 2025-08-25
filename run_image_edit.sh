#!/bin/bash

# Detecta sistema operativo
OS="$(uname)"
if [[ "$OS" == "Linux" ]]; then
    ACTIVATE_SCRIPT="bin/activate"
elif [[ "$OS" == "Darwin" ]]; then
    ACTIVATE_SCRIPT="bin/activate"
elif [[ "$OS" =~ "MINGW" || "$OS" =~ "MSYS" || "$OS" =~ "CYGWIN" ]]; then
    ACTIVATE_SCRIPT="Scripts/activate"
else
    echo "Sistema operativo no soportado: $OS"
    exit 1
fi

# Busca nombre de entorno virtual
if [ -d ".venv" ]; then
    VENV_DIR=".venv"
elif [ -d "venv" ]; then
    VENV_DIR="venv"
else
    # Selecciona el comando de python
    if command -v python3 &>/dev/null; then
        PYTHON=python3
    else
        PYTHON=python
    fi
    echo "Creando entorno virtual en .venv..."
    $PYTHON -m venv .venv
    VENV_DIR=".venv"
fi

# Activa el entorno virtual
if [[ "$OS" =~ "MINGW" || "$OS" =~ "MSYS" || "$OS" =~ "CYGWIN" ]]; then
    source "$VENV_DIR/Scripts/activate"
else
    source "$VENV_DIR/bin/activate"
fi

# Instala dependencias
pip install --upgrade pip
pip install -r requirements.txt

# Ejecuta el script principal
python image_edit_cli.py "$@"
