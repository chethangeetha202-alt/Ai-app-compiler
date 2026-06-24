# Deployment Guide

## Backend Deployment (Render)

1. Create a Render service using the `backend` directory.
2. Set the start command to:
   ```bash
   uvicorn backend.main:app --host 0.0.0.0 --port $PORT
   ```
3. Add environment variables:
   - `OPENAI_API_KEY` (optional)
   - `DATABASE_URL=sqlite:///./ai_app_compiler.db`
4. Render will publish the backend API.

## Frontend Deployment (Vercel)

1. Create a Vercel project from the `frontend` directory.
2. Set the framework preset to Next.js.
3. Define environment variable:
   - `NEXT_PUBLIC_API_URL` pointing to your backend URL
4. Deploy.

## Docker Deployment

Run locally with:
```bash
docker-compose up --build
```

## Local Development

- Backend: `uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000`
- Frontend: `npm install && npm run dev`

## Notes

- The backend is deterministic with temperature=0 style output.
- The frontend includes a Monaco JSON viewer for generated configurations.
