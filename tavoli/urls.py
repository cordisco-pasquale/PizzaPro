from django.urls import path
from . import views

app_name = 'tavoli'

urlpatterns = [
    path('', views.tavoli_lista, name='tavoli_lista'),
    path('aggiungi/', views.tavolo_aggiungi, name='tavolo_aggiungi'),
    path('<int:pk>/modifica/', views.tavolo_modifica, name='tavolo_modifica'),
    path('<int:pk>/elimina/', views.tavolo_elimina, name='tavolo_elimina'),
    path('<int:pk>/stato/', views.tavolo_stato, name='tavolo_stato'),
]
