from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name="home"),
    path('blog/',views.blogs,name="blogs"),
    path('login/',views.loged,name="login"),
    path('sign/',views.register,name="register"),
    path('search/',views.search,name="search"),
    path('logout/',views.logedout,name="logout"),
    path('blog/blogpost-<int:id>/',views.blogpost,name="blogpost")
]
