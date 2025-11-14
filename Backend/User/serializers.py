from rest_framework import serializers
from .models import User
import re
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password, check_password
from rest_framework_simplejwt.tokens import RefreshToken

# SERIALIZER D'INSCRIPTION UTILISATEUR

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'email', 'password', 'nom', 'prenom', 'date_naissance']
        extra_kwargs = {'password': {'write_only': True}}


    # --- Validation du mot de passe
    def validate_password(self, value):
        """
        Vérifie que le mot de passe est fort :
        - au moins 8 caractères
        - contient une majuscule
        - contient un chiffre
        - contient un caractère spécial
        """
        pattern = r'^(?=.*[A-Z])(?=.*[0-9])(?=.*[@$!%*#?&]).{8,}$'
        if not re.match(pattern, value):
            raise serializers.ValidationError(
                "Le mot de passe doit contenir au moins 8 caractères, "
                "une majuscule, un chiffre et un caractère spécial"
            )
        return value

    # --- Validation globale
    def validate(self, data):
        email = data.get("email")
        if email and User.objects.filter(email=email.lower()).exists():
            raise serializers.ValidationError({"email": "Email déjà utilisé"})
        return data

    # --- Création utilisateur
    def create(self, validated_data):
        email = validated_data.get("email").lower()
        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({"email": "Email déjà utilisé"})

        validated_data["email"] = email
        validated_data["password"] = make_password(validated_data["password"])
        return super().create(validated_data)


# SERIALIZER DE CONNEXION UTILISATEUR (JWT)

class CustomTokenSerializer(serializers.Serializer):
    email = serializers.EmailField(
        allow_blank=True,
        required=False,
        error_messages={"invalid": "Format d’email invalide"}
    )
    password = serializers.CharField(write_only=True, allow_blank=True, required=False)

    def validate(self, attrs):
        email = attrs.get("email", "")
        password = attrs.get("password", "")

        # --- Si mot de passe vide → on renvoie uniquement cette erreur
        if not password:
            raise serializers.ValidationError({"password": ["Mot de passe requis"]})

        # --- Si email vide ou invalide
        if not email:
            raise serializers.ValidationError({"email": ["Format d’email invalide"]})
        try:
            validate_email(email)
        except ValidationError:
            raise serializers.ValidationError({"email": ["Format d’email invalide"]})

        # --- Vérifie utilisateur existant
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError({"message": "Identifiants invalides"})

        # --- Vérifie mot de passe
        if not check_password(password, user.password):
            raise serializers.ValidationError({"message": "Identifiants invalides"})

        # --- Génère JWT si tout est valide
        refresh = RefreshToken.for_user(user)
        return {
            "user_id": user.id,
            "email": user.email,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
            "message": "Connexion réussie"
        }
