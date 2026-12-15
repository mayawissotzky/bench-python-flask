from flask import Blueprint, abort, request
from flask_login import current_user

from ..extensions import login_manager

bp = Blueprint("vendors", __name__, url_prefix="/teams/<int:team_id>/vendors")


@bp.before_request
def require_team_membership():
    if not current_user.is_authenticated:
        return login_manager.unauthorized()
    if (request.view_args or {}).get("team_id") != current_user.team_id:
        abort(404)


from . import routes  # noqa: E402,F401
