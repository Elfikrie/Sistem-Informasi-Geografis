from django.urls import path
from django.contrib import admin
from . import views, view_peta

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', view_peta.welcome, name='welcome'),
    path('petasatu/', view_peta.petasatu, name='petasatu'),
    path('petadua/', view_peta.petadua, name='petadua'),
    path('peta-provinsi/', view_peta.peta_provinsi, name='peta_provinsi'),
    path('petani-jawa/', view_peta.petani_jawa, name='peta_jawa')
]