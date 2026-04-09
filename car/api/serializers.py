from rest_framework import serializers
from .models import *
from datetime import datetime

class BrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = Brand
        fields = ('id','name','country','founded_year')
        read_only_fields = ('id',)
    def validate_name(self,value):
        if not value.istitle():
            raise serializers.ValidationError("Ismning bosh harfi katta bo'lishi kerak!")

        if not value.isalpha():
            raise serializers.ValidationError("Ism faqat harflardan tashkil topgan bo'lishi kerak")
        return value

    def validate_country(self, value):
        if not value.istitle():
            raise serializers.ValidationError("Davlatning bosh harfi katta bo'lishi kerak!")

        if not value.isalpha():
            raise serializers.ValidationError("Davlat faqat harflardan tashkil topgan bo'lishi kerak")
        return value

    def validate_founded_year(self, value):
        hozirgi_yil = datetime.now().year
        if not value > hozirgi_yil-150 and value < hozirgi_yil:
            raise serializers.ValidationError("Brand 150 yildan eski bo'lmasligi kerak ")
        return value


class CarSerializer(serializers.ModelSerializer):
    class Meta:
        model = Car
        fields = ('id','car_name','car_year','price','brand')
        read_only_fields = ('id','brand')

    def validate_car_name(self,value):
        if not value.istitle():
            raise serializers.ValidationError("Mashina ismining bosh harfi kattada bo'lishi kerak!")

        if not value.isalpha():
            raise serializers.ValidationError("Mashina ismi harflardan tashkil topgan bo'lishi kerak")
        return value


    def validate_car_year(self, value):
        hozirgi_yil = datetime.now().year
        if not value > hozirgi_yil-50 and value < hozirgi_yil:
            raise serializers.ValidationError("Mashina 50 yildan eski bo'lmasligi kerak ")
        return value

    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx musbat son bo'lishi kerak!")

        if value > 999999999:
            raise serializers.ValidationError("Narx juda baland. Iltimos, qayta tekshiring.")

        return value