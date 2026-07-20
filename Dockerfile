FROM python:3.13-slim

WORKDIR /app

# Install dependencies first, as a separate layer, so Docker can cache them
# and skip reinstalling every time only your code changes.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Now copy the application code.
COPY . .

# Document the port the app listens on.
EXPOSE 8000

# The command that runs when the container starts.
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
