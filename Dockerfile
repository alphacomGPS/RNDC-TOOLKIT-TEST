FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# Instrucciones de uso:
# Construir la imagen:
# docker build -t rndc-tester .
#
# Correr el contenedor:
# docker run -p 8000:8000 rndc-tester
#
# Acceder desde el navegador a:
# http://localhost:8000/