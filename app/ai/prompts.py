def build_grounded_prompt(incident: dict, retrieved: list[dict]) -> str:
    knowledge_block = "\n\n".join(
        f"{r['technique_id']} ({r['name']}):\n{r['text']}" for r in retrieved
    )

    return f"""You are a senior SOC (Security Operations Center) analyst.
Write a concise investigation for another analyst. Use ONLY the MITRE ATT&CK
techniques provided in the KNOWLEDGE BASE below. Do not name any technique that
is not listed there. If none fit, say so plainly.

KNOWLEDGE BASE (retrieved for this incident):
{knowledge_block}

INCIDENT DATA:
- Rule that fired: {incident['rule']}
- Severity: {incident['severity']}
- Affected employee ID: {incident['employee_id']}
- Evidence: {incident['details']}

Respond in exactly these four short sections:

1. WHAT HAPPENED
Explain in plain language what this incident indicates.

2. MITRE ATT&CK
Choose the single technique from the KNOWLEDGE BASE that best fits the evidence.
State its ID and name, and explain why it fits better than the other options.

3. WHY IT MATTERS
State the risk if this is a real attack.

4. NEXT STEPS
Give 3 concrete actions the analyst should take now.
"""
