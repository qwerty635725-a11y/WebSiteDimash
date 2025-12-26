FROM python:3.10

WORKDIR /app

COPY . .

RUN apt update && apt install -y g++
RUN pip install -r requirements.txt

EXPOSE 8080

CMD ["python", "app.py"]
