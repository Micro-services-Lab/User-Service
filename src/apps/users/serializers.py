from django.contrib.auth.models import User
from rest_framework import serializers

from .models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)

    class Meta:
        model = UserProfile
        fields = ["username", "email", "bio", "phone", "avatar"]


class UserDetailSerializer(serializers.ModelSerializer):
    bio = serializers.CharField(source="profile.bio", default="")
    phone = serializers.CharField(source="profile.phone", default="")
    avatar = serializers.URLField(source="profile.avatar", default="")

    class Meta:
        model = User
        fields = ["id", "username", "email", "first_name", "last_name", "bio", "phone", "avatar"]
