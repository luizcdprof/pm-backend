from django.shortcuts import render

# Create your views here.
def listar_livros(request):
    return render(request, 'listar_livros.html')