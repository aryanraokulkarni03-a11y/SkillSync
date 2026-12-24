# SkillSync

Archived hackathon prototype by Team On-Sight for FORTEX36 at SRM AP. Students list skills they can teach and want to learn. SkillSync then finds peers who can help, including pairs who can teach each other.

**Aryan Vishnu Rao** maintained the repository, [integrated teammates' changes](https://github.com/aryanraokulkarni03-a11y/skill-sync/pull/5) and [updated project documentation](https://github.com/aryanraokulkarni03-a11y/skill-sync/commit/74addca). This was a team project. The history also credits other contributors and SkillSync Bot.

## Why the mentor scored 75

In the [synthetic example](backend/tests/test_e2e_integration.py), a third-year CSE student (`u2`) wants to learn machine learning. A fourth-year CSE mentor (`u1`) teaches it and wants to learn React, which the student can teach.

| Signal | Points |
| --- | ---: |
| Mentor proficiency of 5 × 5 | 25 |
| Mentor is one year ahead | 10 |
| Both study CSE | 15 |
| They can exchange skills | 25 |
| **Total** | **75/100** |

The [NetworkX graph](backend/app/services/graph_service.py) links each student to the skills they teach or want to learn. The service finds teachers for the requested skill, excludes the learner and sorts by score. The score is capped at 100. The weights reflect design choices. Their effect on learning was never measured. The matching path uses no LLM. Earlier design notes describe a proposed GraphRAG stage.

## Replay the match

Run these commands from the repository root with Python 3.11 in a fresh virtual environment. After installing dependencies, the tests use an in-memory graph and FastAPI's test client. No login, MongoDB or API key is required.

```sh
cd backend
python -m pip install -r requirements.txt
python -m pytest -q -s tests/test_e2e_integration.py -k demo_mentor
python -m pytest -q
```

The first test prints this result.

```text
u2 -> u1: Machine Learning, 75/100, exchange: React
```

To explore the endpoints, start `python -m uvicorn app.main:app --host 127.0.0.1 --port 8000` from `backend/` with `MONGODB_URI` unset. Open [the local API docs](http://127.0.0.1:8000/docs), run `POST /demo/seed`, then send this body to `POST /match/find`.

```json
{"user_id": "u2", "skill_name": "Machine Learning", "limit": 1}
```

## Frontend and limits

The [frontend](frontend/) uses Next.js 16.1.6, React 19, TypeScript and NextAuth. With Node 22.24.0, run `npm ci`, `npm run lint`, `npm run build` and `npm run dev` from `frontend/`. Open [localhost:3000](http://localhost:3000). Some screens use sample data when the API is unavailable.

Demo login is disabled by default. For an isolated local trial, configure the optional account in [backend/.env.example](backend/.env.example) via an ignored `backend/.env` and use the [frontend template](.env.example) for `frontend/.env.local`. Generate fresh local secrets. Keep this prototype on loopback with fictional records. The API exposes unauthenticated demo and graph actions.

The original project reports, deployment notes and directives describe the hackathon build and earlier plans. The tested setup above replaces those instructions.
