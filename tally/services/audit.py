import logging

from flask_login import current_user

log = logging.getLogger("tally.audit")


def record(action, object_id):
    user = current_user.id if current_user.is_authenticated else None
    log.info("audit action=%s object=%s user=%s", action, object_id, user)
