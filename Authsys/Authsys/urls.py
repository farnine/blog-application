from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("api/", include('api.urls')),
    # avoid duplicate root include — mount the main app under /main/
    path("", include("main.urls")),

]

