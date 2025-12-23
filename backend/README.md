# AI Textbook Backend

The backend for the AI-Native Textbook Generation platform built with FastAPI.

## Features

- **Textbook API**: Endpoints for accessing textbook content
- **AI Assistant**: RAG (Retrieval Augmented Generation) powered Q&A system
- **Authentication**: JWT-based user authentication
- **User Preferences**: Personalization settings storage
- **Rate Limiting**: Protection against API abuse

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL with SQLAlchemy
- **Vector Database**: Qdrant for document embeddings
- **Authentication**: JWT tokens with bcrypt password hashing
- **Embeddings**: Sentence Transformers for lightweight processing

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

3. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

### Textbook
- `GET /api/textbook/chapters` - Get all chapter summaries
- `GET /api/textbook/chapters/{id}` - Get specific chapter content
- `GET /api/textbook/search` - Search textbook content

### AI Assistant
- `POST /api/ai/query` - Submit query to AI assistant
- `GET /api/ai/query/{id}` - Get previous query response

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Authenticate user

### User Preferences
- `GET /api/users/preferences` - Get user preferences
- `PUT /api/users/preferences` - Update user preferences

### Health
- `GET /api/health` - Health check endpoint
- `GET /` - Root endpoint with API info

## Development

Run tests:
```bash
pytest
```

Run tests with coverage:
```bash
pytest --cov=src
```

## Environment Variables

- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: JWT secret key
- `ALGORITHM`: JWT algorithm (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time
- `QDRANT_URL`: Qdrant vector database URL
- `QDRANT_API_KEY`: Qdrant API key
- `EMBEDDING_MODEL`: Sentence transformer model name
- `PORT`: Server port (default: 8000)