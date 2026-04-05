from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.index, name='index'),
    path('add/', views.add_data, name='add'),
    path('edit/<int:id>/', views.edit_data, name='edit'),
    path('delete/<int:id>/', views.delete_data, name='delete'),
]