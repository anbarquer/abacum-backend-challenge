from django.urls import path
from . import views

urlpatterns = [
    path('api/v1/organization/<int:organization_id>/variables/', views.CreateVariablesAPIView.as_view(), name='create_variables_api'),
]
