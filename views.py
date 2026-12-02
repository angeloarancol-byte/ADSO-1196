from django.shortcuts import render

# Create your views here.
def login(request):
    u = request.method.POST
    if request.method == u:
        pass
    return render(request, 'login.html')

def crearUsuario():
    pass
