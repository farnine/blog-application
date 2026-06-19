from django.urls import path 
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns=[
    path("",views.home, name="home"),
    path("register/",views.register, name="register"),
    path("login/",views.MyLoginView.as_view(), name="login"),
    path("logout/",LogoutView.as_view(), name="logout"),
    path("profile/",views.profile, name="profile"),
    path("post/",views.post, name="post"),
    path("post/<int:pk>/",views.individualPost, name="individualPost"),
    path("post/<int:pk>/edit",views.updatePost, name="update")
]