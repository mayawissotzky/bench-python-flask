from markupsafe import Markup


def format_amount(amount, currency="USD"):
    return f"{currency} {amount:,.2f}"


def team_badge(team):
    if team is None:
        return ""
    return Markup(f'<span class="team-badge">{team.name}</span>')


def format_ratio(part, whole):
    if not whole:
        return "0 of 0"
    return f"{part} of {whole}"
