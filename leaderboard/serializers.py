from rest_framework import serializers
from base.models import Scholar
from base.avatar import get_photo_url


class ScholarPerformanceSerializer(serializers.ModelSerializer):
    level = serializers.IntegerField(source='performance.level')
    photo = serializers.SerializerMethodField()

    def get_photo(self, obj):
        return get_photo_url(obj.photo)

    class Meta:
        model = Scholar
        fields = ['id', 'photo', 'username', 'level', 'is_staff']
