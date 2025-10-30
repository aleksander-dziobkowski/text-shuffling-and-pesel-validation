from django.urls import path, include
from . import views

urlpatterns = [
    path('',views.UploadFileView.as_view(),name='upload_page')
]