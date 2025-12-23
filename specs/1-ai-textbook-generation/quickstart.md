# Quickstart Guide: AI-Native Textbook Generation

## Development Setup

### Prerequisites
- Node.js 18+ (for Docusaurus frontend)
- Python 3.9+ (for FastAPI backend)
- Docker (for local Qdrant instance)
- Git

### Frontend Setup (Docusaurus)
```bash
# Clone the repository
git clone <repo-url>
cd ai-textbook-frontend

# Install dependencies
npm install

# Create environment file
cp .env.example .env

# Start development server
npm start
```

### Backend Setup (FastAPI)
```bash
# Navigate to backend directory
cd ai-textbook-backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration

# Start the API server
uvicorn main:app --reload --port 8000
```

### Vector Database Setup (Qdrant)
```bash
# Option 1: Local Docker
docker run -d --name qdrant -p 6333:6333 qdrant/qdrant

# Option 2: Qdrant Cloud (free tier)
# Sign up at https://cloud.qdrant.io/
# Update API key in backend configuration
```

## Environment Configuration

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000
REACT_APP_QDRANT_URL=http://localhost:6333
```

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/textbook_db
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your_api_key_here
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2
SECRET_KEY=your_jwt_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## Running the Application

### Development Mode
1. Start Qdrant: `docker run -d --name qdrant -p 6333:6333 qdrant/qdrant`
2. Start backend: `cd backend && uvicorn main:app --reload --port 8000`
3. Start frontend: `cd frontend && npm start`
4. Access at: http://localhost:3000

### Production Build
```bash
# Build frontend
cd frontend
npm run build

# Serve with a static server or deploy to Vercel
```

## Initial Data Setup

### Import Textbook Content
```bash
# Run the content import script
python scripts/import_content.py --source ./content/textbook.md
```

### Initialize Vector Database
```bash
# Generate embeddings for textbook content
python scripts/generate_embeddings.py --content-path ./content/
```

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration

### Textbook Content
- `GET /api/textbook/chapters` - Get all chapter summaries
- `GET /api/textbook/chapters/{id}` - Get specific chapter content

### AI Assistant
- `POST /api/ai/query` - Submit query to AI assistant
- `GET /api/ai/query/{id}` - Get previous query response

### User Preferences
- `GET /api/users/preferences` - Get user preferences
- `PUT /api/users/preferences` - Update user preferences

## Testing

### Frontend Tests
```bash
npm test
npm run test:coverage
```

### Backend Tests
```bash
python -m pytest tests/
python -m pytest tests/ --cov=app
```

## Deployment

### Frontend (Vercel)
```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

### Backend (Docker)
```bash
# Build and push Docker image
docker build -t ai-textbook-backend .
docker push your-registry/ai-textbook-backend:latest

# Deploy to container service
kubectl apply -f deployment.yaml
```