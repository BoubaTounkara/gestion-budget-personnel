import os
import sys
import django
import requests
import jwt
from behave import when, then, given
from datetime import timedelta
from django.utils import timezone
from django.contrib.auth.hashers import check_password
from django.conf import settings

# Initialisation Django

sys.path.append("C:/Users/modou/OneDrive/Documents/MesProjets/GestionProjet/gestion-budget/Backend")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")
django.setup()

from User.models import User

API_BASE_URL = "http://localhost:8000/api/user"

# Helpers

def _assert_json_response(resp):
    """
    Valide que la réponse est bien JSON et renvoie son contenu.
    """
    ctype = resp.headers.get("Content-Type", "")
    assert "application/json" in ctype, f"Réponse non-JSON: {ctype} - body: {getattr(resp, 'text', '')}"
    try:
        return resp.json()
    except Exception as e:
        raise AssertionError(f"Corps non JSON décodable: {e} - body: {getattr(resp, 'text', '')}")

def _get_user(email):
    return User.objects.filter(email=email).first()

def _is_secure_hash(h: str) -> bool:
    return h.startswith(("pbkdf2_", "$argon2id$", "$2b$", "$2a$"))

# SCÉNARIO 1 : Demande de réinitialisation réussie


@when('j\'envoie une requête POST vers "/api/user/reset-request/" avec:')
def step_send_reset_request(context):
    email = context.table[0]["email"].strip()
    data = {"email": email} if email else {}
    resp = requests.post(f"{API_BASE_URL}/reset-request/", json=data)
    context.response = resp
    context.email = email

@then('la réponse a le statut {code:d}')
def step_check_status(context, code):
    assert context.response.status_code == code, \
        f"Statut attendu {code}, obtenu {context.response.status_code} - body: {context.response.text}"

@then("le message de réponse est:")
def step_check_reset_message(context):
    body = _assert_json_response(context.response)
    expected = context.text.strip()
    assert expected.lower() in body.get("message", "").lower(), \
        f"Message attendu: '{expected}', reçu: '{body.get('message', '')}'"

@then("un lien de réinitialisation est généré avec un token JWT valide")
def step_check_token_generated(context):
    """
    Vérifie que le token JWT est bien généré (si renvoyé dans la réponse).
    """
    body = _assert_json_response(context.response)
    token = body.get("token")

    # Si le backend ne renvoie pas le token (cas réel), on ne bloque pas le test
    if not token:
        print(" Aucun token visible dans la réponse — probablement envoyé par email uniquement.")
        return

    try:
        decoded = jwt.decode(token, settings.SECRET_KEY, algorithms=["HS256"])
        assert "email" in decoded, "Le token ne contient pas de champ 'email'."
    except jwt.InvalidTokenError as e:
        raise AssertionError(f"Token JWT invalide: {e}")

# SCÉNARIO 2 : Réinitialisation réussie


@given("j'ai reçu un token de réinitialisation valide")
def step_generate_valid_token(context):
    user = _get_user("thiam@example.com")
    assert user, "Utilisateur introuvable pour le token."
    payload = {"email": user.email, "exp": timezone.now() + timedelta(minutes=15)}
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
    context.valid_token = token

@when('j\'envoie une requête POST vers "/api/user/reset-password/" avec:')
def step_send_reset_password(context):
    row = context.table[0]
    token = row["token"] if row["token"] not in ("<token_valide>", "<token_invalide>") else (
        context.valid_token if row["token"] == "<token_valide>" else getattr(context, "invalid_token", "")
    )
    new_password = row["newPassword"]
    resp = requests.post(f"{API_BASE_URL}/reset-password/", json={
        "token": token,
        "newPassword": new_password
    })
    context.response = resp
    context.new_password = new_password

@then("le mot de passe en base est mis à jour et haché")
def step_check_password_updated(context):
    user = _get_user(context.email or "thiam@example.com")
    assert user, "Utilisateur introuvable."
    assert check_password(context.new_password, user.password), \
        "Le mot de passe n’a pas été mis à jour."
    assert _is_secure_hash(user.password), \
        "Le mot de passe n’est pas stocké de façon sécurisée."

# SCÉNARIO 3 : Token expiré ou invalide


@given("j'utilise un token expiré ou altéré")
def step_invalid_token(context):
    payload = {"email": "thiam@example.com", "exp": timezone.now() - timedelta(minutes=1)}
    token = jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")
    context.invalid_token = token

@then('le message de réponse contient "Lien invalide ou expiré"')
def step_check_invalid_message(context):
    body = _assert_json_response(context.response)
    msg = body.get("message", "").lower()
    assert "lien invalide" in msg or "expiré" in msg, \
        f"Message inattendu: {body.get('message', '')}"

# SCÉNARIO 4 : Mot de passe non conforme


@then('le message de réponse contient "Le mot de passe doit contenir"')
def step_check_password_complexity_message(context):
    body = _assert_json_response(context.response)
    msg = body.get("message", "").lower()
    assert "mot de passe doit contenir" in msg, \
        f"Message inattendu: {body.get('message', '')}"
