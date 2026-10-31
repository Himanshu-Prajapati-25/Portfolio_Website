from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        return render(request, 'contact.html', {'success': True, 'name': name})
    return render(request, 'contact.html')

def hackathons(request):
    return render(request, 'hackathons.html')

def skills(request):
    return render(request, 'skills.html')
