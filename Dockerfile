# ================================
# 🐍 Base Image
# ================================
FROM python:3.12-slim

# İş qovluğu
WORKDIR /app

# ================================
# ⚙️ Sistem tələbləri
# ================================
RUN apt-get update && apt-get install -y \
    build-essential \
    libpq-dev \
    curl \
    ca-certificates \
    && update-ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Sertifikatları yenilə
RUN apt-get update && apt-get install -y --only-upgrade ca-certificates

# ================================
# 🧰 Python mühitini hazırla
# ================================
# Əvvəlcə setuptools və wheel quraşdır — pkg_resources üçün vacibdir
RUN pip install --upgrade pip setuptools wheel

# ================================
# 📦 Python paketlərini quraşdır
# ================================
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ================================
# 📁 Layihə fayllarını əlavə et
# ================================
COPY . .

# ================================
# 🎨 Statik faylları toplamaq (WhiteNoise üçün)
# ================================
RUN python manage.py collectstatic --noinput || true

# ================================
# 🌐 Port və Gunicorn
# ================================
EXPOSE 8000

CMD ["gunicorn", "book_project.wsgi:application", "--bind", "0.0.0.0:8000"]
