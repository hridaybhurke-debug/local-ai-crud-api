
# Local AI-Powered CRUD API

A backend-only REST API built using FastAPI, SQLite, SQLAlchemy and Ollama. The project integrates a local Llama 3.2 language model and uses systemd for reliable background execution on Linux.

## Features

- Complete CRUD operations for notes
- Local AI-powered question answering
- Persistent AI conversation history
- Update and delete AI history
- Interactive Swagger API documentation
- Linux systemd background service
- Automatic service startup on boot
- Automatic crash recovery
- Service monitoring and logging using journalctl

## Tech Stack

- Python
- FastAPI
- Uvicorn
- SQLite
- SQLAlchemy
- Pydantic
- Ollama
- Llama 3.2 (3B)
- Ubuntu Linux
- Systemd
- Git and GitHub

## Project Structure

```text
local-ai-crud-api/
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── ai.py
├── requirements.txt
├── .gitignore
├── README.md
└── deployment/
    └── local-ai-crud-api.service
```

## Installation

Clone the repository:

```bash
git clone https://github.com/hridaybhurke-debug/local-ai-crud-api.git
cd local-ai-crud-api
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama from https://ollama.com/download and download the model:

```bash
ollama pull llama3.2:3b
```

Ensure Ollama is running, then start the FastAPI server:

```bash
uvicorn main:app --host 127.0.0.1 --port 8000
```

Open Swagger UI:

http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome message |
| GET | /health | Health check |
| POST | /notes/ | Create a note |
| GET | /notes/ | Retrieve all notes |
| GET | /notes/{note_id} | Retrieve a specific note |
| PUT | /notes/{note_id} | Update a note |
| DELETE | /notes/{note_id} | Delete a note |
| POST | /ai/ask | Generate and save an AI response |
| GET | /ai/history | Retrieve AI history |
| PUT | /ai/history/{history_id} | Update AI history |
| DELETE | /ai/history/{history_id} | Delete AI history |

## System Architecture

Client / Swagger UI
        |
        v
FastAPI Backend
        |
        +----> SQLAlchemy ----> SQLite Database
        |
        +----> Ollama API ----> Llama 3.2 Model

Systemd manages the FastAPI background service.

## Systemd Deployment (Linux)

Ensure Python dependencies and Ollama are installed.

Edit deployment/local-ai-crud-api.service to match your Linux username, project directory and virtual environment path.

Copy the service file:

```bash
sudo cp deployment/local-ai-crud-api.service /etc/systemd/system/
```

Reload, enable and start the service:

```bash
sudo systemctl daemon-reload
sudo systemctl enable local-ai-crud-api
sudo systemctl start local-ai-crud-api
```

Check service status:

```bash
systemctl status local-ai-crud-api
```

View service logs:

```bash
journalctl -u local-ai-crud-api -f
```

## Testing and Verification

The following tests were successfully performed:

- Notes CRUD operations
- Local AI response generation
- AI history management
- Linux background service execution
- Automatic restart after simulated application crash
- Automatic service startup after system reboot
- Database persistence after reboot
- Service logging using journalctl

## Learning Outcomes

- REST API development
- Database integration and persistence
- Local language model integration
- Python virtual environment management
- Linux server deployment
- Systemd service management
- Application monitoring and crash recovery
- Git and GitHub version control

## Limitations

- Designed for local development and learning.
- No authentication or authorization is implemented.
- AI responses may contain inaccuracies.
- CPU-only AI inference may be slower.
- The API should not be exposed publicly without appropriate security controls.

## Author

Hriday Bhurke

Information Technology Engineering Student

Developed as part of an internship learning project.

<img width="2932" height="1578" alt="image" src="https://github.com/user-attachments/assets/ab72063d-d23b-4a0f-b458-fe714a4c93d5" />
<img width="2940" height="1400" alt="image" src="https://github.com/user-attachments/assets/efd7bf5c-0808-454d-857e-7ea6e0200524" />
<img width="2896" height="1640" alt="image" src="https://github.com/user-attachments/assets/cfa67ee8-7177-48e6-af8b-e772d2438543" />
<img width="2898" height="1666" alt="image" src="https://github.com/user-attachments/assets/12a03918-f08b-4bd3-ada5-090b76eaad15" />
<img width="2900" height="1650" alt="image" src="https://github.com/user-attachments/assets/e3b24780-8918-4f8c-bc6d-4e8f8f473ee9" />


