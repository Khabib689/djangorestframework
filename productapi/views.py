from django.shortcuts import render
from rest_framework import generics
from productapi.models import Mahsulotlar
from .serializer import MahsulotlarSerializer  # Serializer import

class MahsulotListApiView(generics.ListAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer

class MahsulotDetailApiView(generics.RetrieveAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer
    lookup_field = 'id'

class MahsulotDeleteApiView(generics.DestroyAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer

class MahsulotUpdateApiView(generics.UpdateAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer

class MahsulotCreateApiView(generics.CreateAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer

class MahsulotMixedApiView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Mahsulotlar.objects.all()
    serializer_class = MahsulotlarSerializer