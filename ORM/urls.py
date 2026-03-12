"""
URL configuration for ORM project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path,include
from app import views
from app import middleware
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('model/', views.home, name='home'),
    path('b/', views.values, name='values'),
    path('h/', middleware.my_middleware, name='my_middleware'),
    path('a/', views.aggregate, name='aggregate'),
    path('delete/<int:id>/', views.delete, name='delete'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('insert/', views.insert,name='insert'),
    path('update/<int:id>/', views.update,name='update'),
]
