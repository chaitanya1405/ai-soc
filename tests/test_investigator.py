from app.ai.investigator import build_incident_query


def test_incident_query_includes_rule_and_evidence():
    incident = {
        "rule": "brute_force",
        "severity": "high",
        "employee_id": 5,
        "details": {"source_ip": "45.1.2.3", "failed_attempts": 15},
    }
    query = build_incident_query(incident)

    assert "brute_force" in query
    assert "45.1.2.3" in query
    assert "high" in query


class FakeProvider:
    def generate(self, prompt: str) -> str:
        # Prove the retrieved knowledge actually reached the prompt.
        assert "T1110" in prompt
        return "FAKE INVESTIGATION"


def test_grounded_prompt_contains_retrieved_technique():
    from app.ai.prompts import build_grounded_prompt

    incident = {
        "rule": "brute_force",
        "severity": "high",
        "employee_id": 5,
        "details": {"source_ip": "45.1.2.3"},
    }
    retrieved = [
        {"technique_id": "T1110", "name": "Brute Force", "text": "desc", "distance": 0.2}
    ]
    prompt = build_grounded_prompt(incident, retrieved)

    assert "T1110" in prompt
    assert "Brute Force" in prompt
    FakeProvider().generate(prompt)  # asserts internally
