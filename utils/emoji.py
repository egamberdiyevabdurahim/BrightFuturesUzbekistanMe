


def emoji(idn: int, data: str) -> str:
    """Formats text with a custom Telegram emoji."""
    return f"<tg-emoji emoji-id='{idn}'>{data}</tg-emoji>"