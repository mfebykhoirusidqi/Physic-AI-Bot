FROM python:3.11-slim

# Mengatur direktori kerja
WORKDIR /app

# Menyalin dan menginstal requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Menyalin sisa kode
COPY . .

# Menjalankan aplikasi
CMD ["python", "app.py"]