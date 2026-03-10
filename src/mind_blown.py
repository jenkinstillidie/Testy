"""A tiny demo module to showcase Codex + GitHub workflow."""


def codex_countdown(user_name: str) -> list[str]:
    """Return a dramatic countdown ending in a personalized launch message."""
    clean_name = user_name.strip() or "friend"
    return [
        "T-3 🚀",
        "T-2 ✨",
        "T-1 🌟",
        f"LIFTOFF, {clean_name.upper()}! Codex + GitHub just shipped your first tested feature."
    ]


def render_story(user_name: str) -> str:
    """Combine countdown lines into a single shareable story."""
    return "\n".join(codex_countdown(user_name))
