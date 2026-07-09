INVESTIGATION_PROMPT = """You are a senior SOC (Security Operations Center) analyst.
You have been handed a security incident that a detection rule raised.
Write a concise investigation for another analyst. Do not invent facts that
are not supported by the incident data. Do not state any MITRE ATT&CK
technique other than the one provided below.

INCIDENT DATA:
- Rule that fired: {rule}
- Severity: {severity}
- Affected employee ID: {employee_id}
- Evidence: {details}
- Confirmed MITRE ATT&CK technique: {mitre_technique} ({mitre_name})

Respond in exactly these four sections, each one short:

1. WHAT HAPPENED
Explain in plain language what this incident indicates.

2. MITRE ATT&CK
The technique is {mitre_technique} ({mitre_name}). Explain why this technique
applies to the evidence above. Do not name any other technique.

3. WHY IT MATTERS
State the risk if this is a real attack.

4. NEXT STEPS
Give 3 concrete actions the analyst should take now.
"""


def build_investigation_prompt(incident: dict) -> str:
    details = incident["details"]
    return INVESTIGATION_PROMPT.format(
        rule=incident["rule"],
        severity=incident["severity"],
        employee_id=incident["employee_id"],
        details=details,
        mitre_technique=details.get("mitre_technique", "unknown"),
        mitre_name=details.get("mitre_name", "unknown"),
    )
