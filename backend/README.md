# NeuroX Backend

This is the backend for NeuroX, a cognitive AI assistant designed to eventually support long-term memory, user modeling, goal tracking, and autonomous reasoning.

## Week 1 Deliverables
- FastAPI server setup with modular architecture
- SQLite Database with SQLAlchemy ORM
- Ollama integration (using Qwen3:8B or similar)
- Goal tracking API
- Chat API with memory and goal-awareness
- Reflection system to analyze recent history and active goals

## Setup Instructions

1. **Install dependencies:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Run Ollama:**
   Ensure Ollama is running and the required model is pulled. By default, it expects `qwen2.5:7b` but you can change it in `core/config.py` or via environment variables.
   ```bash
   ollama run qwen2.5:7b
   ```

3. **Start the API server:**
   ```bash
   cd backend
   uvicorn app:app --reload
   ```
   The API docs will be available at `http://localhost:8000/docs`.

## Available APIs
- `GET /` - Health check
- `POST /goals` - Create a goal
- `GET /goals` - List goals
- `PUT /goals/{id}` - Update a goal
- `DELETE /goals/{id}` - Delete a goal
- `POST /chat` - Send a message to the AI
- `POST /reflections/generate` - Trigger a reflection on recent interactions and goals
