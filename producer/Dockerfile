FROM python:3.11-slim

copy requirement.txt .

run pip install -r requirements.txt

copy . .

cmd ["py", "app/main.py"]