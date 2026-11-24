from django.urls import path
from django.urls import include
from gempaBumi import view_geografis


urlpatterns = [
    path('', view_geografis.gempaSatu, name='welcome'),
    path('gempabumi/', include('gempaBumi.urls')),
]
