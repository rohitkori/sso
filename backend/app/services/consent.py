from fastapi import Request
from sqlalchemy.orm import Session

from app.models import Scope, ServiceProvider, User, UserConsent, UserSession


def user_consent(db, form_data, request: Request):
    session_id = request.headers.get("session_id")

    if not session_id:
        return False

    session = db.query(UserSession).filter(UserSession.session_id == session_id).first()
    service_provider = db.query(ServiceProvider).filter(ServiceProvider.client_id == form_data.client_id).first()
    scopes = form_data.scope.split(" ")

    print("scopes:", scopes)

    for scp in scopes:
        scope = db.query(Scope).filter(Scope.scope == scp).first()

        existing_consent = db.query(UserConsent).filter(
            (UserConsent.user_id == session.user_id)
            & (UserConsent.service_provider_id == service_provider.id)
            & (UserConsent.scope_id == scope.id)
        ).first()

        if scope and not existing_consent:
            consent = UserConsent(
                user_id=session.user_id,
                service_provider_id=service_provider.id,
                scope_id=scope.id,
            )
            db.add(consent)
            db.commit()
            print("consent:", consent)

    return True


def verify_consent(db, client_id, user_id):
    user = db.query(User).filter(User.id == user_id).first()
    service_provider = db.query(ServiceProvider).filter(ServiceProvider.client_id == client_id).first()
    for scope in service_provider.scopes:
        user_consent = db.query(UserConsent).filter(
            UserConsent.user_id == user.id,
            UserConsent.service_provider_id == service_provider.id,
            UserConsent.scope_id == scope.id,
        ).first()
        if not user_consent:
            return False
    return True


def get_scopes_with_spaces(service_provider_id: int, db: Session):
    service_provider = db.query(ServiceProvider).filter(ServiceProvider.id == service_provider_id).first()

    if not service_provider:
        return None

    scopes_str = " ".join(scope.scope for scope in service_provider.scopes)
    return scopes_str
