from django.urls import path

from garage_api.views import CarsListApiView, CarDetailApiView, manufacturers_list_view, manufacturer_details_view, \
    PartsListCreateAPIView, PartRetrieveUpdateDestroyAPIView, ManufacturerListCreateApiView

urlpatterns = [
    path('cars/', CarsListApiView.as_view()),
    path('car/<int:pk>/', CarDetailApiView.as_view()),
    path('manufacturers/', ManufacturerListCreateApiView.as_view()),
    path('manufacturer/<int:pk>/', manufacturer_details_view),
    path('parts/', PartsListCreateAPIView.as_view()),
    path('part/<int:pk>/', PartRetrieveUpdateDestroyAPIView.as_view()),
]