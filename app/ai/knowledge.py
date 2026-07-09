# A small ATT&CK knowledge base. In a real system this would be far larger
# and sourced from the official MITRE ATT&CK dataset.
ATTACK_TECHNIQUES = [
    {
        "technique_id": "T1110",
        "name": "Brute Force",
        "text": (
            "Brute Force (T1110): Adversaries may use brute force techniques "
            "to gain access to accounts when passwords are unknown or when "
            "password hashes are obtained. This includes repeated failed "
            "login attempts from one or more source addresses against a "
            "single account in a short time window. Sub-techniques include "
            "password guessing, password cracking, password spraying, and "
            "credential stuffing."
        ),
    },
    {
        "technique_id": "T1078",
        "name": "Valid Accounts",
        "text": (
            "Valid Accounts (T1078): Adversaries may obtain and abuse "
            "credentials of existing accounts to gain initial access, "
            "persistence, or privilege escalation. A successful login "
            "following many failures, or logins from unusual locations, can "
            "indicate abuse of valid accounts."
        ),
    },
    {
        "technique_id": "T1021",
        "name": "Remote Services",
        "text": (
            "Remote Services (T1021): Adversaries may use valid accounts to "
            "log into remote services such as SSH, RDP, or VPN to move "
            "laterally through an environment. Unusual remote-service logins "
            "for a user can indicate lateral movement."
        ),
    },
    {
        "technique_id": "T1046",
        "name": "Network Service Discovery",
        "text": (
            "Network Service Discovery (T1046): Adversaries may attempt to "
            "get a listing of services running on remote hosts, including "
            "those that may be vulnerable. A single source connecting to many "
            "ports or hosts in a short window can indicate a port scan."
        ),
    },
    {
        "technique_id": "T1048",
        "name": "Exfiltration Over Alternative Protocol",
        "text": (
            "Exfiltration Over Alternative Protocol (T1048): Adversaries may "
            "steal data by exfiltrating it over a different protocol. Large "
            "outbound transfers or unusual data volumes for a user can "
            "indicate data exfiltration."
        ),
    },
]
