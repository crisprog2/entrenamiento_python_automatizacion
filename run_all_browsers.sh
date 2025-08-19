#!/bin/bash

# Limpiar reportes anteriores
echo "Limpiando reportes anteriores..."
rm -rf reports/*

# Activar entorno virtual
source venv/bin/activate

for browser in chrome firefox
  do
    echo "Ejecutando pruebas en: $browser"
    pytest tests/steps/ --browser=$browser --alluredir=reports/$browser --maxfail=1 --disable-warnings -v
  done

echo "Para ver el reporte de Allure ejecuta:"
echo "allure serve reports/chrome" # o reports/firefox según el navegador
