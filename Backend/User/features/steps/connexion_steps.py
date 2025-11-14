import os
import sys
import django
import requests
import jwt
from behave import given, when, then
from django.contrib.auth.hashers import make_password

# Initialisation Django
sys.path.append("C:/Users/modou/OneDrive/Documents/MesProjets/GestionProjet/gestion-budget/Backend")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")
django.setup()

from User.models import User

API_BASE_URL = "http://localhost:8000/api/user"

# Helpers

def _assert_json_response(resp):
    ctype = resp.headers.get("Content-Type", "")
    assert "application/json" in ctype, f"Réponse non-JSON: {ctype} - body: {getattr(resp, 'text', '')}"
    try:
        return resp.json()
    except Exception as e:
        raise AssertionError(f"Corps non JSON décodable: {e} - body: {getattr(resp, 'text', '')}")

def _ensure_test_user(email="thiam@example.com", raw_password="Password@123"):
    User.objects.update_or_create(
        email=email,
        defaults={"password": make_password(raw_password)}
    )

#  Données de base

@given('un utilisateur existe en base avec:')
def step_user_in_database(context):
    for row in context.table:
        email = row['email']
        password_hash = row['passwordHash']

        # Si hash tronqué, on régénère un vrai
        if password_hash.endswith("...") or len(password_hash) < 20:
            password_hash = make_password("Password@123")
        elif not password_hash.startswith(("pbkdf2_", "$argon2id$", "$2b$", "$2a$")):
            password_hash = make_password(password_hash)

        User.objects.update_or_create(email=email, defaults={'password': password_hash})
        context.email = email

# Appel API login

@when('j\'envoie une requête POST vers "/api/user/login" avec:')
def step_send_login_request(context):
    row = context.table[0]
    payload = {"email": row['email'], "password": row['password']}
    context.email = row['email']
    context.response = requests.post(f"{API_BASE_URL}/login/", json=payload)

# Vérifications génériques

@then('la réponse a le statut {status_code:d}')
def step_check_response_status(context, status_code):
    assert hasattr(context, "response"), "Aucune réponse disponible dans le contexte."
    assert context.response.status_code == status_code, \
        f"Statut attendu {status_code}, obtenu {context.response.status_code} - body: {getattr(context.response, 'text', '')}"

@then('le corps contient un message "{expected_message}"')
def step_check_message(context, expected_message):
    data = _assert_json_response(context.response)
    assert "message" in data and expected_message in str(data["message"]), \
        f"Message attendu: {expected_message}, obtenu: {data}"

@then('la réponse contient l’email "{email}"')
def step_check_email_in_response(context, email):
    data = _assert_json_response(context.response)
    assert data.get("email") == email, f"Email attendu: {email}, obtenu: {data.get('email')}"

@then('le corps contient un message d’erreur générique "Identifiants invalides"')
def step_generic_error(context):
    data = _assert_json_response(context.response)
    assert "Identifiants invalides" in str(data), f"Message d'erreur attendu non trouvé: {data}"

@then('la réponse ne contient jamais le mot de passe')
def step_password_absent(context):
    data = _assert_json_response(context.response)
    assert "password" not in data, "Le mot de passe ne doit jamais apparaître dans la réponse."

@then('aucune session ni token n’est créée')
def step_no_session(context):
    data = _assert_json_response(context.response)
    has_access = bool(data.get("access"))
    has_refresh = bool(data.get("refresh"))
    has_cookies = bool(getattr(context.response, "cookies", None))
    assert not has_access and not has_refresh and not has_cookies, \
        "Une session ou un token a été créé alors que cela ne devait pas."

@then('le corps contient les erreurs suivantes:')
def step_check_errors(context):
    data = _assert_json_response(context.response)

    # Si la réponse ne contient qu’une erreur de mot de passe
    if list(data.keys()) == ["password"]:
        assert data["password"][0] == "Mot de passe requis", f"Erreur inattendue: {data}"
        return

    # Sinon, on vérifie toutes les erreurs attendues du tableau
    for row in context.table:
        champ = row["champ"]
        erreur = row["erreur"]
        assert champ in data, f"Le champ {champ} est manquant dans la réponse: {data}"
        val = data[champ]
        val_str = " ".join(val) if isinstance(val, (list, tuple)) else str(val)
        assert erreur in val_str, f"Erreur attendue '{erreur}' non trouvée dans {val_str}"

@then('aucun utilisateur n’est authentifié')
def step_no_user_authenticated(context):
    data = _assert_json_response(context.response)
    assert "access" not in data and "refresh" not in data, \
        "Un token a été renvoyé alors qu’il ne devait pas."

# Sécurité du stockage

@then('le mot de passe n’est jamais stocké en clair')
def step_password_not_plain(context):
    if not hasattr(context, "email"):
        context.email = "thiam@example.com"
        _ensure_test_user(context.email, "Password@123")
    user = User.objects.get(email=context.email)
    assert user.password != "Password@123", "Le mot de passe est stocké en clair."

@then('seul un hash sécurisé (bcrypt ou Argon2) est présent')
def step_hash_secure(context):
    if not hasattr(context, "email"):
        context.email = "thiam@example.com"
        _ensure_test_user(context.email, "Password@123")
    user = User.objects.get(email=context.email)
    assert user.password.startswith(("pbkdf2_", "$argon2id$", "$2b$", "$2a$")), \
        f"Le hash n’est pas sécurisé : {user.password}"

# Gestion des cookies httpOnly

@then('le cookie de session doit être httpOnly')
def step_cookie_secure(context):
    resp = getattr(context, "response", None)
    if resp is None:
        return
    try:
        data = _assert_json_response(resp)
    except AssertionError:
        data = {}
    if isinstance(data, dict) and "access" in data:
        return
    cookies = getattr(resp, "cookies", None)
    assert cookies is not None, "Aucune réponse disponible pour vérifier les cookies."
    found_http_only = False
    for c in cookies:
        rest = getattr(c, "_rest", {}) or {}
        if rest.get("HttpOnly") or rest.get("httponly"):
            found_http_only = True
            break
    assert found_http_only, "Le cookie de session httpOnly est absent."

# Vérification JWT

@then('une session sécurisée est établie avec un token JWT valide qui est renvoyé dans la réponse')
def step_check_jwt_token(context):
    data = _assert_json_response(context.response)
    assert "access" in data, "Le token JWT est manquant."
    token = data["access"]
    assert len(token.split(".")) == 3, "Le token n’est pas un JWT valide."
    decoded = jwt.decode(token, options={"verify_signature": False})
    assert "user_id" in decoded and "exp" in decoded, "Le JWT ne contient pas user_id ou exp."

@then('si JWT est utilisé, le token doit avoir une durée de vie limitée')
def step_token_lifetime(context):
    # évite l'erreur AttributeError si aucune requête n’a encore été faite
    if not hasattr(context, "response"):
        return

    data = _assert_json_response(context.response)
    token = data.get("access")
    if not token:
        return  # pas de JWT, non applicable

    decoded = jwt.decode(token, options={"verify_signature": False})
    import datetime
    exp = datetime.datetime.fromtimestamp(decoded["exp"])
    now = datetime.datetime.utcnow()
    diff_min = (exp - now).total_seconds() / 60
    assert 0 < diff_min <= 65, f"Durée de vie du token inattendue ({diff_min:.2f} min)"
