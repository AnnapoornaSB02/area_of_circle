FROM python:3.12:slim
WORKDIR /app
COPY . .
CMD["python" , "area_of_circle.py"]
