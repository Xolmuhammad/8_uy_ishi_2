
from rest_framework.views import APIView
from rest_framework.request import Request
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from .models import Brand,Car
from .serializers import *

class BrandView(APIView):
    def get_brand(self,pk):
        brand = Brand.objects.filter(pk=pk).first()
        if not brand:
            raise NotFound(detail="Brand topilmadi.")
        return brand

    def get(self,request:Request,pk=None):
        if pk:

            brand = self.get_brand(pk)

            serializer = BrandSerializer(brand)

            return Response(serializer.data)

        brands = Brand.objects.all()
        serializer = BrandSerializer(brands,many=True)
        return Response(serializer.data)

    def post(self,request:Request):
        serializer = BrandSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot saqlandi"})

    def put(self,request:Request,pk=None):
        brand = self.get_brand(pk)
        serializer = BrandSerializer(instance=brand,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot yangilandi."})

    def patch(self,request:Request,pk):
        brand = self.get_brand(pk)
        serializer = BrandSerializer(instance=brand,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot yangilandi."})

    def delete(self,request:Request,pk):
        brand = self.get_brand(pk)
        brand.delete()
        return Response({'message':"Ma'lumotlar o'chirildi."})


class CarView(APIView):
    def get_car(self,pk):
        car = Car.objects.filter(pk=pk).first()
        if not car:
            raise NotFound(detail="Car topilmadi.")
        return car

    def get(self,request:Request,pk=None):
        if pk:

            car = self.get_car(pk)

            serializer = CarSerializer(car)

            return Response(serializer.data)

        cars = Car.objects.all()
        serializer = CarSerializer(cars,many=True)
        return Response(serializer.data)

    def post(self,request:Request):
        serializer = CarSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot saqlandi"})

    def put(self,request:Request,pk=None):
        car = self.get_car(pk)
        serializer = CarSerializer(instance=car,data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot yangilandi."})

    def patch(self,request:Request,pk):
        car = self.get_car(pk)
        serializer = CarSerializer(instance=car,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response({'message':"Ma'lumot yangilandi."})

    def delete(self,request:Request,pk):
        car = self.get_car(pk)
        car.delete()
        return Response({'message':"Ma'lumotlar o'chirildi."})
