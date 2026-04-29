from django.urls import path
from . import views

urlpatterns = [
    # Donors
    path('donors/', views.donor_list, name='donor_list'),
    path('donors/register/', views.donor_create, name='donor_create'),

    # Requests
    path('requests/', views.request_list, name='request_list'),
    path('requests/create/', views.request_create, name='request_create'),

    path('contact/', views.contact_page, name='contact'),
]