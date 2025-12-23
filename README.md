# AI-Native Textbook: Physical AI & Humanoid Robotics

A comprehensive textbook platform with AI-powered assistance for learning about Physical AI and Humanoid Robotics. This project combines a Docusaurus frontend with a FastAPI backend to create an interactive educational experience.

## Features

- **Interactive Textbook**: 10-chapter textbook on Physical AI & Humanoid Robotics
- **AI Assistant**: RAG (Retrieval Augmented Generation) powered Q&A system
- **Personalization**: User preferences for font size, themes, and layout
- **Multi-language Support**: Urdu translation capability (planned)
- **Responsive Design**: Works on all device sizes

## Table of Contents

1. [Introduction to Physical AI](./frontend/docs/chapter-1.md)
2. [Humanoid Robot Anatomy & Design](./frontend/docs/chapter-2.md)
3. [Sensors and Actuators](./frontend/docs/chapter-3.md)
4. [Robot Kinematics & Dynamics](./frontend/docs/chapter-4.md)
5. [Control Systems for Humanoids](./frontend/docs/chapter-5.md)
6. [Robot Perception (Vision, Touch, Audio)](./frontend/docs/chapter-6.md)
7. [Locomotion, Balance & Manipulation](./frontend/docs/chapter-7.md)
8. [ROS 2 and Robot Software Architecture](./frontend/docs/chapter-8.md)
9. [Simulation & Digital Twins](./frontend/docs/chapter-9.md)
10. [AI for Humanoid Robots (Learning, VLA, Autonomy)](./frontend/docs/chapter-10.md)

## Tech Stack

### Frontend
- **Framework**: [Docusaurus](https://docusaurus.io/) - Static site generator optimized for documentation
- **Language**: JavaScript/TypeScript
- **Styling**: CSS with support for dark/light themes

### Backend
- **Framework**: [FastAPI](https://fastapi.tiangolo.com/) - Modern, fast web framework for Python
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Vector Database**: [Qdrant](https://qdrant.tech/) - Vector similarity search engine
- **Embeddings**: Sentence Transformers for lightweight processing
- **Authentication**: JWT tokens with bcrypt password hashing

### Infrastructure
- **Deployment**: Vercel (frontend), Docker containers (backend)
- **Containerization**: Docker & Docker Compose
- **API Documentation**: Automatic OpenAPI/Swagger docs

## Architecture

The application follows a microservices architecture with clear separation of concerns:

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Frontend      │◄──►│    Backend       │◄──►│  Vector Store   │
│  (Docusaurus)   │    │   (FastAPI)      │    │   (Qdrant)      │
└─────────────────┘    └──────────────────┘    └─────────────────┘
         │                       │                        │
         ▼                       ▼                        ▼
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Textbook      │    │ Authentication   │    │   Embeddings    │
│   Content       │    │     Service      │    │  Generation     │
└─────────────────┘    └──────────────────┘    └─────────────────┘
```

## Getting Started

### Prerequisites

- Node.js 18+ (for frontend)
- Python 3.9+ (for backend)
- Docker & Docker Compose (for containerized deployment)
- Git

### Quick Start with Docker

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai-textbook
   ```

2. Start the entire application:
   ```bash
   docker-compose up -d
   ```

3. Access the application:
   - Frontend: http://localhost:3000
   - Backend API docs: http://localhost:8000/api/docs

### Manual Setup

#### Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm start
   ```

#### Backend

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. Start the development server:
   ```bash
   uvicorn main:app --reload
   ```

## API Endpoints

### Textbook API
- `GET /api/textbook/chapters` - Get all chapter summaries
- `GET /api/textbook/chapters/{id}` - Get specific chapter content
- `GET /api/textbook/search` - Search textbook content

### AI Assistant API
- `POST /api/ai/query` - Submit query to AI assistant
- `GET /api/ai/query/{id}` - Get previous query response

### Authentication API
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Authenticate user

### User Preferences API
- `GET /api/users/preferences` - Get user preferences
- `PUT /api/users/preferences` - Update user preferences

### Health Check
- `GET /api/health` - Verify API status

## Development

### Adding New Textbook Content

1. Add new chapters to the `frontend/docs/` directory
2. Update the sidebar configuration in `frontend/sidebars.js`
3. Update the intro page in `frontend/docs/intro.md` to include links to new chapters

### Extending AI Capabilities

1. Add new embedding processing in the backend
2. Update the RAG system in `backend/src/api/ai.py`
3. Ensure new content is properly indexed in Qdrant

### Running Tests

#### Backend Tests
```bash
cd backend
pytest
```

#### Frontend Tests
```bash
cd frontend
npm test
```

## Deployment

### Frontend (Vercel)
The frontend is optimized for deployment to Vercel:

1. Connect your repository to Vercel
2. Set build command: `npm run build`
3. Set output directory: `build`

### Backend (Docker)
The backend can be deployed using the provided Dockerfile:

1. Build the image: `docker build -t ai-textbook-backend .`
2. Push to your container registry
3. Deploy to your preferred container platform

## Project Structure

```
ai-textbook/
├── frontend/                 # Docusaurus frontend
│   ├── docs/                 # Textbook content
│   ├── src/                  # Custom components
│   ├── src/components/       # React components
│   │   └── AIAssistant/      # AI assistant component
│   ├── docusaurus.config.js  # Docusaurus configuration
│   └── sidebars.js          # Navigation configuration
├── backend/                  # FastAPI backend
│   ├── src/                  # Source code
│   │   ├── api/              # API route definitions
│   │   ├── models/           # Database models
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── services/         # Business logic
│   │   └── utils/            # Utility functions
│   ├── main.py              # Application entry point
│   └── requirements.txt     # Python dependencies
├── docker-compose.yml       # Container orchestration
└── README.md              # This file
```

## Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Add tests if applicable
5. Commit your changes: `git commit -m 'Add amazing feature'`
6. Push to the branch: `git push origin feature/amazing-feature`
7. Open a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- [Docusaurus](https://docusaurus.io/) for the excellent documentation framework
- [FastAPI](https://fastapi.tiangolo.com/) for the modern Python web framework
- [Qdrant](https://qdrant.tech/) for the vector search capabilities
- The open-source community for the various libraries and tools used in this project