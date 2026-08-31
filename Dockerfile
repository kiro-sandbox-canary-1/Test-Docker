# Use an official slim Python base image to keep the image small.
FROM python:3.11-slim

# Prevent Python from writing .pyc files and force stdout/stderr to be
# unbuffered so logs show up immediately in `docker logs`.
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# All application code lives here inside the image.
WORKDIR /app

# Install dependencies first so this layer is cached and only rebuilt
# when requirements.txt changes (not on every source edit).
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the application source and tests.
COPY app.py test_app.py ./

# Create and switch to a non-root user for better security.
RUN useradd --create-home appuser
USER appuser

# Document the port the app listens on.
EXPOSE 8000

# Run the app with Flask's built-in server. For production you would use
# a WSGI server such as gunicorn, but this keeps the learning setup simple.
CMD ["python", "app.py"]
