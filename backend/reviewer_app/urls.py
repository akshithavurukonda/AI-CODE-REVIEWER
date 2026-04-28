from django.urls import path
from . import views

urlpatterns = [
    # Auth endpoints
    path('register/', views.api_register, name='api_register'),
    path('login/', views.api_login, name='api_login'),
    
    # User endpoints
    path('profile/', views.api_user_profile, name='api_user_profile'),
    
    # Code snippet endpoints
    path('snippets/', views.api_code_snippets, name='api_code_snippets'),
    path('snippets/<int:pk>/', views.api_code_snippet_detail, name='api_code_snippet_detail'),
    
    # Review endpoints
    path('snippets/<int:pk>/reviews/', views.api_reviews, name='api_reviews'),
    path('snippets/<int:pk>/review/', views.api_review_code, name='api_review_code'),
    
    # Dashboard endpoint
    path('dashboard/stats/', views.api_dashboard_stats, name='api_dashboard_stats'),
]
