# file: myFoodWebsiteFinal/urls.py
from django.contrib import admin
from django.urls import path
from myFoodsApp.views import StarterListView, MainCourseListView, DessertListView,  add_to_cart, view_cart, update_cart,clear_cart, checkout, HomeView, AboutView, ContactView, RegisterView, LoginView

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # for navigation-bar
    path('', HomeView.as_view(), name='home'),
    path('about/', AboutView.as_view(), name='about'),
    path('contact/', ContactView.as_view(), name='contact'),
     
    # main-items urls
    path('starters/', StarterListView.as_view(), name='starters'),
    path('main-courses/', MainCourseListView.as_view(), name='main_courses'),
    path('desserts/', DessertListView.as_view(), name='desserts'),
    path('add-to-cart/', add_to_cart, name='add_to_cart'),
    path('view-cart/', view_cart, name='view_cart'),
    path('update-cart/', update_cart, name='update_cart'),
    path('clear-cart/', clear_cart, name='clear_cart'),
    path('checkout/', checkout, name='checkout'),
    
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
