from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def sobre(request):
    return render(request, 'sobre.html')

def contato(request):
    return render(request, 'contato.html')

def ajuda(request):
    return render(request, 'ajuda.html')

def exibir_item(request, id):
    return render(request, "exibir_item.html", {'id': id})

def perfil(request, usuario):
    return render(request, 'perfil.html', {'usuario': usuario})

def dia_semana(request, numero):

    dias = {
        1: 'Segunda-feira',
        2: 'Terça-feira',
        3: 'Quarta-feira',
        4: 'Quinta-feira',
        5: 'Sexta-feira',
        6: 'Sábado',
        7: 'Domingo'
    }

    if numero in dias:
        dia = dias[numero]
    else:
        dia = 'Número inválido! Informe um número de 1 a 7.'

    return render(request, 'dia_semana.html', {'dia': dia})


def dia_semana(request, numero):

    dias = {
        1: 'Domingo',
        2: 'Segunda-feira',
        3: 'Terça-feira',
        4: 'Quarta-feira',
        5: 'Quinta-feira',
        6: 'Sexta-feira',
        7: 'Sábado'
    }

    if numero in dias:
        dia = dias[numero]
    else:
        dia = 'Número inválido! Informe um número de 1 a 7.'

    return render(request, 'dia_semana.html', {'dia': dia})