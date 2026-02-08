from django.urls import path
from .views import customer_profile

urlpatterns = [
    path("<int:customer_id>/", customer_profile, name="customer_profile"),
]