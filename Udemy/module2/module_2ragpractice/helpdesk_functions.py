TICKETS = {
    "TCK-1001": {"status": "open", "subject": "VPN keeps disconnecting"},
    "TCK-1002": {"status": "resolved", "subject": "Cannot install desktop client"},
}


def reset_password(username: str) -> dict:
    return {"username": username, "status": "reset_email_sent"}


def check_ticket_status(ticket_id: str) -> dict:
    ticket = TICKETS.get(ticket_id)
    if ticket is None:
        return {"ticket_id": ticket_id, "status": "not_found"}
    return {"ticket_id": ticket_id, **ticket}


def open_support_ticket(subject: str, description: str) -> dict:
    ticket_id = f"TCK-{1000 + len(TICKETS) + 1}"
    TICKETS[ticket_id] = {"status": "open", "subject": subject, "description": description}
    return {"ticket_id": ticket_id, "status": "open"}


FUNCTION_SCHEMAS = [
    {
        "name": "reset_password",
        "description": "Send a password reset email to the given username.",
        "parameters": {
            "type": "object",
            "properties": {"username": {"type": "string"}},
            "required": ["username"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "name": "check_ticket_status",
        "description": "Look up the current status of a support ticket by its ID.",
        "parameters": {
            "type": "object",
            "properties": {"ticket_id": {"type": "string"}},
            "required": ["ticket_id"],
            "additionalProperties": False,
        },
        "strict": True,
    },
    {
        "name": "open_support_ticket",
        "description": "Open a new IT support ticket.",
        "parameters": {
            "type": "object",
            "properties": {
                "subject": {"type": "string"},
                "description": {"type": "string"},
            },
            "required": ["subject", "description"],
            "additionalProperties": False,
        },
        "strict": True,
    },
]

FUNCTIONS = {
    "reset_password": reset_password,
    "check_ticket_status": check_ticket_status,
    "open_support_ticket": open_support_ticket,
}
