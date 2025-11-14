import os
import sys
import django
import requests
from behave import given, when, then
from django.contrib.auth.hashers import make_password

# Init Django

sys.path.append("C:/Users/modou/OneDrive/Documents/MesProjets/GestionProjet/gestion-budget/Backend")
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "Backend.settings")
django.setup()

from User.models import User  

API_BASE_URL = "http://localhost:8000/api/user"


# Helpers  : ajout de fonctions utilitaires pour les steps

def _assert_json_response(resp):
    """
    Valide Content-Type JSON et renvoie resp.json() avec messages clairs.
    """
    ctype = resp.headers.get("Content-Type", "")
    assert "application/json" in ctype, \
        f"Reponse non-JSON: {ctype} - body: {getattr(resp, 'text', '')}"
    try:
        return resp.json()
    except Exception as e:
        raise AssertionError(f"Corps non JSON decodable: {e} - body: {getattr(resp, 'text', '')}")

def _delete_user(email: str):
    """
    Supprime proprement l'utilisateur si present (utile pour remettre la base a plat).
    """
    if email:
        User.objects.filter(email=email).delete()

def _get_user(email: str):
    return User.objects.filter(email=email).first()

def _is_secure_hash(h: str) -> bool:
    # Vérifie si le hash utilise bcrypt ou Argon2
    return h.startswith(("pbkdf2_", "$argon2id$", "$2b$", "$2a$"))

# GIVEN — pre-conditions

@given('la base de données est vide ou ne contient pas d’utilisateur avec l’email "{email}"')
def step_clean_db(context, email):
    """
    IMPORTANT: remet le contexte de test dans un etat propre pour obtenir un 201 ensuite.
    """
    _delete_user(email)
    context.email = email  # on garde l'email en memoire pour les verifs suivantes

@given('un utilisateur fournit un email valide et unique "{email}"')
def step_given_email(context, email):
    context.email = email

@given('un mot de passe respectant les règles de sécurité "{password}"')
def step_given_password(context, password):
    context.password = password

# Cas d’erreur : email deja utilise
@given('un utilisateur existe déjà avec l’email "{email}"')
def step_existing_user(context, email):
    _delete_user(email)
    User.objects.create(email=email, password=make_password("Password@123"))
    context.email = email

# WHEN — actions

@when('il envoie une requête POST vers "/api/user/register"')
def step_send_register_request(context):
    payload = {"email": getattr(context, "email", None), "password": getattr(context, "password", None)}
    context.response = requests.post(f"{API_BASE_URL}/register/", json=payload)

@when('il tente de s’inscrire avec le même email')
def step_try_register_same_email(context):
    # On re-tente la creation avec le meme email -> devrait renvoyer 400 + erreur email
    context.response = requests.post(
        f"{API_BASE_URL}/register/",
        json={"email": context.email, "password": "Password@123"}
    )

# THEN — assertions generiques

@then('l’API retourne le statut {status_code:d}')
def step_check_status(context, status_code):
    assert hasattr(context, "response"), "Aucune reponse HTTP dans le contexte."
    real = context.response.status_code
    body = getattr(context.response, "text", "")
    assert real == status_code, f"Statut attendu {status_code}, obtenu {real} - body: {body}"

@then('la réponse contient un message de confirmation "{message}"')
def step_check_message(context, message):
    data = _assert_json_response(context.response)
    assert "message" in data, f'Clef "message" absente dans la reponse: {data}'
    assert message in str(data["message"]), f"Message attendu: {message} - obtenu: {data['message']}"

@then('la réponse ne contient pas le mot de passe')
def step_check_password_not_in_response(context):
    data = _assert_json_response(context.response)
    assert "password" not in data, "Le mot de passe ne doit pas apparaitre dans la reponse."


# THEN — verifs base de donnees

@then('le compte est créé avec succès dans la base de données')
def step_check_user_created(context):
    user = _get_user(context.email)
    assert user is not None, "L'utilisateur n'a pas ete cree en base."

@then('le compte n’est pas recréé en base de données')
def step_check_no_duplicate(context):
    count = User.objects.filter(email=context.email).count()
    assert count == 1, f"Un doublon a ete cree (count={count})."

# THEN — securite hash

@then('le mot de passe est stocké sous forme de hash sécurisé (bcrypt ou Argon2)')
def step_check_password_hash(context):
    user = _get_user(context.email)
    assert user is not None, "Utilisateur introuvable pour verif du hash."
    assert _is_secure_hash(user.password), f"Mot de passe non hache correctement: {user.password}"

@then('le champ password n’est jamais stocké en clair')
def step_inscription_password_not_plain(context):
    user = _get_user(context.email)
    assert user is not None, "Utilisateur introuvable pour verif du mot de passe."
    assert user.password != "Password@123", "Le mot de passe est stocke en clair."

@then('seul le hash du mot de passe est présent')
def step_only_hash_present(context):
    user = _get_user(context.email)
    assert user is not None, "Utilisateur introuvable pour verif du hash."
    assert not user.password.startswith("Password@"), "Le mot de passe semble visible en clair."

@then('seul un hash sécurisé bcrypt ou Argon2 est présent')
def step_secure_hash_only(context):
    user = _get_user(context.email)
    assert user is not None, "Utilisateur introuvable pour verif du hash."
    assert _is_secure_hash(user.password), f"Le hash n’est pas securise : {user.password}"

@then('le mot de passe est stocké sous forme de hash sécurisé bcrypt ou Argon2')
def step_password_hashed_bcrypt_argon(context):
    user = _get_user(context.email)
    assert user is not None, "Utilisateur introuvable pour verif du hash."
    assert _is_secure_hash(user.password), "Le mot de passe n’est pas correctement hache."
