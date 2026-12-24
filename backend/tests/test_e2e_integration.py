"""Replay a mentor search in FastAPI without a database or HTTP listener."""

from fastapi.testclient import TestClient

from app.main import app


def test_demo_mentor_exchange():
    with TestClient(app) as client:
        assert client.get("/health").json()["database"] == "disconnected"
        assert client.post("/demo/seed").status_code == 200
        assert client.get("/stats").json()["total_users"] == 6
        request = {"user_id": "u2", "skill_name": "Machine Learning", "limit": 1}
        response = client.post("/match/find", json=request)
        assert response.status_code == 200
        mentor, = response.json()
        assert mentor["user_id"] == "u1"
        assert mentor["proficiency"] == 5
        assert mentor["mutual_exchange"] == "React"
        assert mentor["match_score"] == 25 + 10 + 15 + 25
        print(f"{request['user_id']} -> {mentor['user_id']}: "
              f"{request['skill_name']}, {mentor['match_score']:.0f}/100, "
              f"exchange: {mentor['mutual_exchange']}")
        connections = client.get("/user/u1/connections").json()
        assert {"skill": "React"} in connections["learning"]
        assert client.get("/user/missing/connections").status_code == 404
        assert client.post("/match/find", json={**request, "skill_name": "Missing"}).json() == []


def test_limit_keeps_highest_score_regardless_of_insertion_order():
    def user(uid, year, proficiency):
        return {
            "id": uid, "name": uid, "email": f"{uid}@example.org", "branch": "CSE", "year": year,
            "skills": [{
                "user_id": uid, "skill_id": "s1", "skill_name": "Python",
                "proficiency": proficiency, "is_teaching": uid != "learner",
                "is_learning": uid == "learner",
            }],
        }

    graph = {
        "skills": [{"id": "s1", "name": "Python"}],
        "users": [user("learner", 1, 1), user("junior", 2, 2), user("senior", 4, 5)],
    }
    request = {"user_id": "learner", "skill_name": "Python", "limit": 1}
    with TestClient(app) as client:
        assert client.post("/graph/build", json=graph).status_code == 200
        mentor, = client.post("/match/find", json=request).json()
        assert mentor["user_id"] == "senior"
        assert mentor["match_score"] == 70
        assert client.post("/match/find", json={**request, "limit": 0}).status_code == 422
