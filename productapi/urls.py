from django.urls import path
from .views import MahsulotListApiView
from .views import MahsulotDetailApiView, MahsulotMixedApiView
from .views import MahsulotDeleteApiView, MahsulotUpdateApiView, MahsulotCreateApiView

urlpatterns = [
        path('mahsulotlar/', MahsulotListApiView.as_view()),
        path('mahsulot/<int:pk>/', MahsulotDetailApiView.as_view()),
        path('mahsulot/delete/<int:pk>/', MahsulotDeleteApiView.as_view()),
        path("mahsulot/update/<int:pk>/", MahsulotUpdateApiView.as_view()),
        path("mahsulot/create/", MahsulotCreateApiView.as_view()),
        path("mahsulot/mixed/<int:pk>/", MahsulotMixedApiView.as_view()),

]