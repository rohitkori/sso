from app.models import AuthorizationCode, ServiceProvider


def generate_authorization_code(db, user_id, client_id: str):
    service_provider = db.query(ServiceProvider).filter(ServiceProvider.client_id == client_id).first()
    authorization_code_entry = AuthorizationCode(user_id=user_id, service_provider_id=service_provider.id)
    db.add(authorization_code_entry)
    db.commit()
    return authorization_code_entry.code
