from django.shortcuts import render, HttpResponse

# Create your views here.
def hello(request, nome, idade):
    return HttpResponse('<h1>Hello, {} ! Sua idade é {}</h1>'.format(nome, idade))
    ##return HttpResponse(f'<h1>Hello, {nome} ! Sua idade é {idade}</h1>')
 
def complemento(request,job, year ):
    return HttpResponse(f'<h1>trabalho com {job} desde {year}</h1>')   