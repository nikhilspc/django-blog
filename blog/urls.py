# from django.urls import path
# from . import views

# app_name = "blog"

# urlpatterns = [
#     path('', views.home, name='home'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('post/<slug:slug>/', views.post_detail, name='post_detail'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('post/<slug:slug>/', views.post_detail, name='post_detail'),
]