from django.shortcuts import render
import datetime

def home(request):
    """View para a página inicial."""
    context = {
        'titulo': 'Bem-vindo ao Meu Site',
        'descricao': 'Este é o meu site pessoal, onde compartilho meus projetos e informações sobre mim.',
        'ano_atual': datetime.datetime.now().year, # Adiciona o ano atual ao contexto para exibição no rodapé
    }
    return render(request, 'core/home.html', context)

# def projetos(request):
#     """View para a página de projetos."""
#     return render(request, 'core/projetos.html')

#def contato(request):
#     """View para a página de contato."""
#    return render(request, 'core/contato.html')