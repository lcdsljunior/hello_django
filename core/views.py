from django.shortcuts import render, HttpResponse

# Create your views here.
def hello(request, nome, idade):
    return HttpResponse('<h1>Hello, {} ! Sua idade é {}</h1>'.format(nome, idade))
    ##return HttpResponse(f'<h1>Hello, {nome} ! Sua idade é {idade}</h1>')
 
def complemento(request,job, year ):
    return HttpResponse(f'<h1>trabalho com {job} desde {year}</h1>')

def soma(request,a,b):
    soma = a + b
    return HttpResponse(f'<h1>A soma de {a} + {b} é <span>{soma}</span></h1>')

def divisao(request,a,b):
    divisao = a / b
    
    if b == 0:
        return HttpResponse(f'<h1>Não é possível dividir por zero</h1>')
    else:
        return HttpResponse(f'<h1>A divisão de {a} com {b} é <span>{divisao}</span></h1>')

def subtracao(request, a, b):
    subtracao = a - b
    
    if a < 0 or b < 0:
        return HttpResponse(f'<h1>Não é possível subtrair números negativos</h1>')   
    else:
        return HttpResponse(f'<h1>A subtração de {a} - {b} é <span>{subtracao}</span></h1>')