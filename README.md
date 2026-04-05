A modular FastAPI-based backend service for LLM-powered text generation, summarization, and chat using local models via Ollama.

## Features

- Text Generation endpoint
- Summarization endpoint
- Chat-based interaction
- Modular architecture (routes, services, models)
- Swagger UI for API testing
- Local LLM inference using Ollama

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Ollama (Llama3)
- REST API
## Project Structure
app/
main.py
routes/
services/
models/


## Running the Project

### 1. Install dependencies

pip install -r requirements.txt


### 2. Run server

uvicorn app.main:app --reload


### 3. Open Swagger UI

http://127.0.0.1:8000/docs


## Screenshots

### API Overview
![Swagger UI](screenshots/swagger.png)

### Chat Endpoint
![Chat](screenshots/chat1.png)
![Chat](screenshots/chat2.png)

### Summarization Endpoint
![Summarize](screenshots/summarize1.png)
![Summarize](screenshots/summarize2.png)

### Health Check
![Home](screenshots/home.png)
# LLM API Service


## Future Improvements

- Add conversation memory for chat
- Deploy API to cloud
- Add authentication

## Author

Raj Solkar
