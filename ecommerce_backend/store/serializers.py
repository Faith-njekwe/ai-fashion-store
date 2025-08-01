from rest_framework import serializers
from .models import MenProduct, WomenProduct, ChildrenProduct, Accessory

class MenProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = MenProduct
        fields = '__all__'

class WomenProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = WomenProduct
        fields = '__all__'

class ChildrenProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChildrenProduct
        fields = '__all__'

class AccessorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Accessory
        fields = '__all__'
