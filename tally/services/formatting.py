from markupsafe import Markup


def format_amount(amount, currency="USD"):
    return f"{currency} {amount:,.2f}"


def team_badge(team):
    if team is None:
        return ""
    return Markup(f'<span class="team-badge">{team.name}</span>')


def format_count(n, singular, plural=None):
    word = singular if n == 1 else (plural or singular + "s")
    return f"{n} {word}"
