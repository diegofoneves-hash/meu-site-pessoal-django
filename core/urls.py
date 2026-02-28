from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('projetos/', views.projetos, name='projetos'), # Rota para a página de projetos (criaremos depois)
    # path('contato/', views.contato, name='contato'), # Rota para a página de contato (criaremos depois)
]