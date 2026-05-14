FROM python:3.11-alpine

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]



# Docker builds image:
#   1. Start with Python 3.11 on Alpine Linux
#   2. Create /app directory
#   3. Copy requirements.txt → install packages
#   4. Copy main.py
#   5. Image is ready 

# Docker runs container:
#   6. Uvicorn starts
#   7. Loads main.py → finds app = FastAPI()
#   8. Listens on 0.0.0.0:8000
#   9. FastAPI runs startup() → connects to MySQL
#   10. Ready to accept requests 