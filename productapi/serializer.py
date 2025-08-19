from .models import Mahsulotlar
from rest_framework import serializers

class MahsulotlarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mahsulotlar
        fields = '__all__'