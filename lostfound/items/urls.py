from django.urls import path
from . import views

app_name = 'items'

urlpatterns = [
    path('', views.ItemListView.as_view(), name='item_list'),
    path('report/', views.ItemCreateView.as_view(), name='item_create'),
    path('item/<int:pk>/', views.ItemDetailView.as_view(), name='item_detail'),
    path('item/<int:pk>/verify/', views.mark_verified, name='item_verify'),
    path('item/<int:pk>/resolve/', views.mark_resolved, name='item_resolve'),
]
