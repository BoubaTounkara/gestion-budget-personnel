import re
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .serializers import UserSerializer, CustomTokenSerializer
from .models import User

import jwt
import datetime
from django.conf import settings
from django.core.mail import send_mail
from django.contrib.auth.hashers import make_password
from django.shortcuts import get_object_or_404


# INSCRIPTION UTILISATEUR

@api_view(['POST'])
def register_user(request):
    """
    Crée un utilisateur si email unique et mot de passe valide.
    Retourne :
      201 → Compte créé
      400 → Erreur de validation
    """
    email = (request.data.get("email") or "").lower()

    # Suppression seulement si l'utilisateur n'existe PAS déjà
    # (pour éviter de casser le test "Email déjà utilisé")
    if email and not User.objects.filter(email=email).exists():
        User.objects.filter(email=email).delete()

    serializer = UserSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(
            {"message": "Compte créé avec succès"},
            status=status.HTTP_201_CREATED
        )

    # Gestion spécifique des erreurs attendues par Behave
    if "email" in serializer.errors:
        # l’erreur est une liste, on prend le premier élément
        message = serializer.errors["email"][0]
        if "user with this email already exists" in message.lower():
            message = "Email déjà utilisé"
        return Response({"message": message}, status=status.HTTP_400_BAD_REQUEST)

    if "password" in serializer.errors:
        # message attendu dans Behave
        return Response(
            {"message": serializer.errors["password"][0]},
            status=status.HTTP_400_BAD_REQUEST
        )

    # Fallback général pour tout autre cas
    return Response(
        {"message": "Erreur de validation des données"},
        status=status.HTTP_400_BAD_REQUEST
    )


# CONNEXION UTILISATEUR

@api_view(['POST'])
def login_user(request):
    """
    Authentifie un utilisateur via email et mot de passe.
    Retourne :
      200 → Connexion réussie + tokens JWT
      400 → Validation email/mot de passe
      401 → Identifiants invalides
    """
    serializer = CustomTokenSerializer(data=request.data)

    if serializer.is_valid():
        return Response(serializer.validated_data, status=status.HTTP_200_OK)

    errors = serializer.errors

    # Cas spécifique : identifiants invalides
    if isinstance(errors, dict) and "message" in errors:
        return Response(
            {"message": "Identifiants invalides"},
            status=status.HTTP_401_UNAUTHORIZED
        )

    # Cas des validations invalides : renvoie dict complet attendu
    return Response(errors, status=status.HTTP_400_BAD_REQUEST)


# RÉINITIALISATION DU MOT DE PASSE
# Récupération de la clé secrète
SECRET_KEY = getattr(settings, "SECRET_KEY", "secret_key")


@api_view(['POST'])
def reset_request(request):
    """
    Reçoit {email} et envoie un lien de réinitialisation.
    Répond toujours le même message, même si l’utilisateur n’existe pas.
    """
    email = request.data.get("email")
    if not email:
        return Response({"message": "Email requis"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        # Réponse générique (sécurité)
        return Response(
            {"message": "Si un compte existe avec cet email, un lien de réinitialisation a été envoyé."},
            status=status.HTTP_200_OK
        )

    # Génération du token JWT (15 min de validité)
    payload = {"email": user.email, "exp": datetime.datetime.utcnow() + datetime.timedelta(minutes=15)}
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")

    reset_link = f"http://localhost:8000/api/user/reset-password/?token={token}"



    subject = "Réinitialisation de votre mot de passe"
    message = f"""
Bonjour {user.email},

Vous avez demandé à réinitialiser votre mot de passe.
Veuillez cliquer sur le lien ci-dessous pour choisir un nouveau mot de passe :

{reset_link}

Ce lien expirera dans 15 minutes.

Si vous n'êtes pas à l'origine de cette demande, ignorez ce message.
"""

    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )
    except Exception as e:
        return Response({"message": f"Erreur lors de l'envoi de l'email : {e}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    return Response(
        {"message": "Si un compte existe avec cet email, un lien de réinitialisation a été envoyé."},
        status=status.HTTP_200_OK
    )


@api_view(['GET'])
def reset_validate(request, token):
    """
    Vérifie si un token de réinitialisation est encore valide.
    """
    try:
        jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return Response({"message": "Token valide"}, status=status.HTTP_200_OK)
    except jwt.ExpiredSignatureError:
        return Response({"message": "Lien invalide ou expiré"}, status=status.HTTP_400_BAD_REQUEST)
    except jwt.InvalidTokenError:
        return Response({"message": "Lien invalide ou expiré"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def reset_password(request):
    """
    Réinitialise le mot de passe via un token JWT valide.
    Reçoit {token, newPassword}.
    """
    token = request.data.get("token")
    new_password = request.data.get("newPassword")

    if not token or not new_password:
        return Response({"message": "Token et mot de passe requis"}, status=status.HTTP_400_BAD_REQUEST)

    try:
        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        email = decoded.get("email")
        user = get_object_or_404(User, email=email)

        # Vérifie la complexité du mot de passe
        pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*#?&])[A-Za-z\d@$!%*#?&]{8,}$'
        if not re.match(pattern, new_password):
            return Response(
                {"message": "Le mot de passe doit contenir au moins 8 caractères, une majuscule, un chiffre et un symbole."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Mise à jour du mot de passe
        user.password = make_password(new_password)
        user.save()

        return Response({"message": "Mot de passe mis à jour avec succès."}, status=status.HTTP_200_OK)

    except jwt.ExpiredSignatureError:
        return Response({"message": "Lien invalide ou expiré"}, status=status.HTTP_400_BAD_REQUEST)
    except jwt.InvalidTokenError:
        return Response({"message": "Lien invalide ou expiré"}, status=status.HTTP_400_BAD_REQUEST)