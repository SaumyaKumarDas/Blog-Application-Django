from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),      # Changed views.login -> views.login_view
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),    # Changed views.logout -> views.logout_view
    path('post/create/', views.create_post, name='create_post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
]