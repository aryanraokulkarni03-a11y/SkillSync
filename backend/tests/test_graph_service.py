"""Exercise the public graph service with fictional users."""

from app.models import Skill, User, UserSkill
from app.services.graph_service import GraphService


def test_graph_logic():
    python = Skill(id="s1", name="Python", category="Code")
    react = Skill(id="s2", name="React", category="Code")
    mentor = User(
        id="u1", name="Teacher", email="mentor@example.org", year=4, branch="CSE",
        skills=[
            UserSkill(user_id="u1", skill_id="s1", skill_name="Python", proficiency=5, is_teaching=True),
        ],
    )
    student = User(
        id="u2", name="Student", email="student@example.org", year=2, branch="CSE",
        skills=[
            UserSkill(user_id="u2", skill_id="s1", skill_name="Python", proficiency=1, is_learning=True),
        ],
    )
    graph = GraphService()
    graph.build_graph([mentor, student], [python, react])
    assert graph.G.number_of_nodes() == 4
    matches = graph.find_matches(seeker_id="u2", skill_name="python")
    assert [match.user_id for match in matches] == ["u1"]
    assert matches[0].match_score == 25 + 20 + 15
    assert matches[0].mutual_exchange is None
    assert graph.find_matches("u2", "React") == []
    assert graph.find_matches("u1", "Python") == []
    assert graph.find_matches("missing", "Python") == []
