FROM python:3.12-slim
WORKDIR /Python-API
COPY . .
RUN pip install -r requirements.txt
CMD ["fastapi","run", "main.py"]