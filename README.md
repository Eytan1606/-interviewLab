# InterviewLab (from scratch)

A minimal end-to-end MVP: FastAPI backend + Postgres + React (Vite) frontend. Dockerized.

## Run

```bash
# In this folder
docker compose up --build
```

- Backend: http://localhost:8000 (docs at /docs)
- Frontend: http://localhost:5173

Default admin is seeded: `admin@example.com` / `adminadmin`

## Quick smoke tests

```bash
curl http://localhost:8000/healthz

# Register
curl -X POST http://localhost:8000/api/auth/register   -H "Content-Type: application/json"   -d '{"email":"u1@test.com","password":"pass1234"}'

# Login
TOKEN=$(curl -s -X POST http://localhost:8000/api/auth/login   -H "Content-Type: application/json"   -d '{"email":"u1@test.com","password":"pass1234"}' | jq -r .access_token)
echo $TOKEN

# Current user
curl http://localhost:8000/api/users/me -H "Authorization: Bearer $TOKEN"

# Questions
curl http://localhost:8000/api/questions/
curl http://localhost:8000/api/questions/two-sum

# Submit
curl -X POST http://localhost:8000/api/submissions/   -H "Authorization: Bearer $TOKEN"   -H "Content-Type: application/json"   -d '{"question_slug":"two-sum","language":"python","code":"print(42)"}'
```
