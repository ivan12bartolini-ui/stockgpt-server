PASOS PARA USAR ESTE SERVIDOR EN RENDER:

1. Ir a https://render.com, crear cuenta e iniciar sesión.
2. Ir a "New +" > "Web Service"
3. Elegir "Upload a folder" y subir esta carpeta comprimida.
4. Configurar:
   - Name: lo que quieras (ej. stockgpt)
   - Build Command: pip install -r requirements.txt
   - Start Command: python app.py
5. Agregar variable de entorno:
   - KEY: WEBHOOK_URL
   - VALUE: tu link de Make (ej. https://hook.us2.make.com/....)
6. Deploy y listo.
