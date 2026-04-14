from django.urls import path
from . import views

app_name = 'magazzino'

urlpatterns = [
    path('', views.ingredienti_lista, name='ingredienti_lista'),
    path('aggiungi/', views.ingrediente_aggiungi, name='ingrediente_aggiungi'),
    path('<int:pk>/modifica/', views.ingrediente_modifica, name='ingrediente_modifica'),
    path('<int:pk>/elimina/', views.ingrediente_elimina, name='ingrediente_elimina'),
    path('<int:pk>/carico/', views.carico_magazzino, name='carico_magazzino'),
    path('<int:pk>/scarico/', views.scarico_magazzino, name='scarico_magazzino'),
]
