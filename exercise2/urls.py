from django.urls import path, include
from . import views

urlpatterns = [
    path('',views.PeselFormView.as_view(),name='pesel_validator')
]