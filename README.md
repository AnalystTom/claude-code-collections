# Claude Code Collections Manager

A visual management platform for Claude Code configurations - prompts, custom slash commands, agents, hooks, and CLAUDE.md files. Enable drag-and-drop file management and organize your Claude Code setups.

## Features

- **Collection Management**: Create, edit, and delete configuration collections
- **Drag-and-Drop Import**: Drop files directly to import configurations
- **Multiple Config Types**: Support for CLAUDE.md, commands, hooks, skills, and settings
- **Search & Filter**: Full-text search across all configurations
- **Dark/Light Mode**: Toggle between themes
- **Syntax Highlighting**: Preview configurations with proper highlighting

## Tech Stack

**Frontend:**
- Vue 3 + TypeScript
- Pinia (state management)
- Vue Router
- Vite 5

**Backend:**
- FastAPI
- SQLAlchemy
- SQLite
- Python 3.11+

## Getting Started

### Prerequisites

- Node.js 20+
- Python 3.11+
- uv (Python package manager)

### Backend Setup

```bash
cd backend
uv sync
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

The frontend will be available at `http://localhost:5173` and will proxy API requests to the backend at `http://localhost:8000`.

### Production Build

```bash
# Frontend
cd frontend
npm run build
npm run preview -- --host 0.0.0.0 --port 5173

# Backend (same as dev)
cd backend
uv run uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/health | Health check |
| GET | /api/collections | List all collections |
| POST | /api/collections | Create collection |
| GET | /api/collections/{id} | Get collection with configs |
| PUT | /api/collections/{id} | Update collection |
| DELETE | /api/collections/{id} | Delete collection |
| POST | /api/collections/{id}/configurations | Add configuration |
| PUT | /api/configurations/{id} | Update configuration |
| DELETE | /api/configurations/{id} | Delete configuration |
| GET | /api/tags | List all tags |
| POST | /api/tags | Create tag |
| GET | /api/search?q= | Search configurations |

## Configuration Types

- **claude_md**: CLAUDE.md project instruction files
- **command**: Custom slash commands (.claude/commands/*.md)
- **hook**: Pre/post tool use hooks (.claude/hooks/*.py)
- **skill**: Skill definitions (.claude/skills/*/SKILL.md)
- **settings**: Settings JSON (.claude/settings.json)

## Project Structure

```
.
├── backend/
│   ├── src/
│   │   ├── main.py          # FastAPI app
│   │   ├── database.py      # SQLite connection
│   │   ├── models.py        # SQLAlchemy models
│   │   ├── schemas.py       # Pydantic schemas
│   │   └── routers/
│   │       ├── collections.py
│   │       ├── configurations.py
│   │       ├── tags.py
│   │       ├── search.py
│   │       └── github.py
│   └── pyproject.toml
├── frontend/
│   ├── src/
│   │   ├── main.ts
│   │   ├── App.vue
│   │   ├── router/
│   │   ├── services/
│   │   ├── stores/
│   │   ├── views/
│   │   └── components/
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## License

MIT
