from django.urls import path
from . import views

app_name = 'ordini'

urlpatterns = [
    path('', views.ordini_lista, name='ordini_lista'),
    path('tavolo/<int:tavolo_pk>/', views.apri_cassa_tavolo, name='cassa_tavolo'),
    path('banco/', views.apri_cassa_banco, name='cassa_banco'),
    path('cassa/<int:ordine_pk>/', views.cassa, name='cassa'),
    path('cassa/<int:ordine_pk>/aggiungi/', views.aggiungi_prodotto, name='aggiungi_prodotto'),
    path('cassa/<int:ordine_pk>/riga/<int:riga_pk>/inc/', views.incrementa_riga, name='incrementa_riga'),
    path('cassa/<int:ordine_pk>/riga/<int:riga_pk>/dec/', views.decrementa_riga, name='decrementa_riga'),
    path('cassa/<int:ordine_pk>/riga/<int:riga_pk>/elimina/', views.elimina_riga, name='elimina_riga'),
    path('cassa/<int:ordine_pk>/invia/', views.invia_ordine, name='invia_ordine'),
    path('cassa/<int:ordine_pk>/chiudi/', views.chiudi_ordine, name='chiudi_ordine'),
    path('cassa/<int:ordine_pk>/annulla/', views.annulla_ordine, name='annulla_ordine'),
    # KDS
    path('kds/', views.kds, name='kds'),
    path('kds/<int:ordine_pk>/pronto/', views.kds_pronto, name='kds_pronto'),
    path('kds/<int:ordine_pk>/ripristina/', views.kds_ripristina, name='kds_ripristina'),
]
