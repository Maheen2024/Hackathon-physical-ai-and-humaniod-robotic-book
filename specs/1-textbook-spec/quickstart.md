# Quickstart Guide: Physical AI & Humanoid Robotics Textbook

**Date**: 2025-12-06
**Feature**: 1-textbook-spec

## Overview

This guide provides a quick setup and deployment process for the Physical AI & Humanoid Robotics textbook platform. The platform consists of a Docusaurus frontend for the textbook content and a FastAPI backend for AI services, authentication, and user management.

## Prerequisites

- Node.js 18+ (for Docusaurus frontend)
- Python 3.11+ (for FastAPI backend)
- Docker and Docker Compose (for local development)
- Access to OpenAI API (for embeddings and chat functionality)
- Neon Postgres account (or local Postgres instance)
- Qdrant instance (local or cloud)

## Local Development Setup

### 1. Clone and Initialize the Repository

```bash
git clone <repository-url>
cd <repository-name>
```

### 2. Set Up Backend (FastAPI)

1. Navigate to the backend directory:
   ```bash
   cd backend
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and database URLs
   ```

4. Run database migrations:
   ```bash
   alembic upgrade head
   ```

5. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --port 8000
   ```

### 3. Set Up Frontend (Docusaurus)

1. Navigate to the frontend directory:
   ```bash
   cd frontend  # or root directory if Docusaurus is at root
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your backend API URL
   ```

4. Start the development server:
   ```bash
   npm run start
   ```

### 4. Set Up Vector Database (Qdrant)

1. If using Docker, run:
   ```bash
   docker-compose up -d qdrant
   ```

2. If using cloud Qdrant, ensure your API keys are configured in the backend environment.

### 5. Initialize Content Embeddings

1. After setting up the backend and vector database, run the content embedding script:
   ```bash
   python scripts/embed_content.py
   ```

## Production Deployment

### GitHub Pages Deployment

1. Build the Docusaurus site:
   ```bash
   npm run build
   ```

2. Deploy to GitHub Pages:
   ```bash
   npm run deploy
   ```

### Vercel Deployment

1. For backend API deployment to Vercel, ensure you have the Vercel CLI installed:
   ```bash
   npm i -g vercel
   ```

2. Deploy the backend:
   ```bash
   cd backend
   vercel --prod
   ```

3. For frontend deployment to Vercel:
   ```bash
   cd frontend
   vercel --prod
   ```

## Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost/dbname
QDRANT_URL=http://localhost:6333
QDRANT_API_KEY=your-qdrant-api-key
OPENAI_API_KEY=your-openai-api-key
JWT_SECRET_KEY=your-jwt-secret
BETTER_AUTH_SECRET=your-better-auth-secret
```

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000
REACT_APP_SITE_URL=http://localhost:3000
```

## Key Endpoints

- Backend API: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- API Documentation: `http://localhost:8000/docs`
- Qdrant Dashboard: `http://localhost:6333/dashboard`

## Testing the Setup

1. Visit the frontend at `http://localhost:3000`
2. Register a new account using the registration form
3. Verify that you can access textbook content
4. Test the AI chat functionality
5. Verify that progress tracking works

## Troubleshooting

### Common Issues

1. **Backend not connecting to database**: Ensure your DATABASE_URL is correct and the database server is running.

2. **Qdrant connection errors**: Verify that Qdrant is running and accessible at the configured URL.

3. **OpenAI API errors**: Check that your OpenAI API key is valid and you have sufficient credits.

4. **Content not displaying**: Ensure that content embedding has been completed successfully.

### Useful Commands

- Check backend health: `curl http://localhost:8000/health`
- Check Qdrant status: `curl http://localhost:6333/health`
- Run backend tests: `pytest`
- Run frontend tests: `npm test`
- Build frontend: `npm run build`
- Build backend Docker image: `docker build -t textbook-backend .`

## Next Steps

1. Add textbook content to the `content/` directory following the module structure
2. Customize the Docusaurus theme and styling
3. Set up CI/CD pipelines for automated deployment
4. Implement additional personalization features
5. Add more modules and chapters to the textbook