from base.models import *  
from base.avatar import get_photo_url
from rest_framework import serializers

class ViewProfileSerializer(serializers.ModelSerializer): 
    photo = serializers.SerializerMethodField()

    def get_photo(self, obj):
        return get_photo_url(obj.photo)

    class Meta: 
        model = Scholar
        exclude = ['email', 'password', 'is_active', 'groups', 'user_permissions']

class ViewPerformanceSerializer(serializers.ModelSerializer): 
    correct_ratio = models.DecimalField()
    class Meta: 
        model = Performance 
        fields = ['id', 'level', 'experience', 'attempted', 'correct', 'correct_ratio']

class ScholarSerializer(serializers.Serializer):
    id = serializers.IntegerField() 
    username = serializers.CharField()

class SearchProfileSerializer(serializers.ModelSerializer):
    photo = serializers.SerializerMethodField()
    level = serializers.IntegerField(source='performance.level', read_only=True)

    def get_photo(self, obj):
        return get_photo_url(obj.photo)

    class Meta:
        model = Scholar
        fields = ['id', 'username', 'photo', 'semester', 'subscribed', 'is_staff', 'level']

class FullProfileSerializer(serializers.Serializer): 
    profile_info = ViewProfileSerializer()
    performance_info = ViewPerformanceSerializer()
    follower_count = serializers.IntegerField()
    followee_count = serializers.IntegerField()
    followers = serializers.ListField(child=ScholarSerializer())
    followees = serializers.ListField(child=ScholarSerializer())

class UpdateProfileSerializer(serializers.ModelSerializer):
    photo = serializers.ImageField(use_url=True, allow_null=True, required=False)

    class Meta:
        model = Scholar
        fields = ['username', 'photo', 'semester', 'bio']
        
        # Configure the other three fields to accept null and be optional
        extra_kwargs = {
            'username': {'allow_null': True, 'required': False},
            'semester': {'allow_null': True, 'required': False},
            'bio': {'allow_null': True, 'required': False},
        }

