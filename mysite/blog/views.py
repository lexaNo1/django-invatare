from django.shortcuts import render

def home(request):
    context = {'nume': 'Alexandru'}
    return render(request, 'blog/home.html', context)
    