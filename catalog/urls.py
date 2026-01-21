from django.urls import path

from .views import home_view, category_detail_nested

app_name = 'catalog'

urlpatterns = [
    path("", home_view, name="home"),
    path("category/<slug:parent_slug>/<slug:slug>/",
         category_detail_nested,
         name="category_nested"),
]
