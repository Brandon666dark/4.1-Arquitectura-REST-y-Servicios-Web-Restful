"""
URL configuration for configuracion project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include # Importante: añade 'include'
from rest_framework.routers import DefaultRouter
from api_rest.views import TareaViewSet # Asegúrate de que el nombre coincida

# 1. Configuramos el Router de DRF
router = DefaultRouter()
router.register(r'tareas', TareaViewSet)

# 2. Registramos las rutas
urlpatterns = [
    path('admin/', admin.site.urls),
    # Esta línea es la que te falta:
    path('api/', include(router.urls)), 
]
