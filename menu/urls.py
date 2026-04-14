from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.prodotti_lista, name='prodotti_lista'),
    path('aggiungi/', views.prodotto_aggiungi, name='prodotto_aggiungi'),
    path('<int:pk>/modifica/', views.prodotto_modifica, name='prodotto_modifica'),
    path('<int:pk>/elimina/', views.prodotto_elimina, name='prodotto_elimina'),

    path('extra/', views.extra_lista, name='extra_lista'),
    path('extra/aggiungi/', views.extra_aggiungi, name='extra_aggiungi'),
    path('extra/<int:pk>/modifica/', views.extra_modifica, name='extra_modifica'),
    path('extra/<int:pk>/elimina/', views.extra_elimina, name='extra_elimina'),

    path('categorie/', views.categorie_lista, name='categorie_lista'),
    path('categorie/aggiungi/', views.categoria_aggiungi, name='categoria_aggiungi'),
    path('categorie/<int:pk>/modifica/', views.categoria_modifica, name='categoria_modifica'),
    path('categorie/<int:pk>/elimina/', views.categoria_elimina, name='categoria_elimina'),
]
