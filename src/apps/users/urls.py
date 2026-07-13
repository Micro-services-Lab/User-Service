from django.urls import path

from .views import ProfileView, UserDetailView

urlpatterns = [
    path("profile/", ProfileView.as_view(), name="user-profile"),
    path("<int:id>/", UserDetailView.as_view(), name="user-detail"),
]
