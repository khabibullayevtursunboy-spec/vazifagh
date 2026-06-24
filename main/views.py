from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("login") # Ro'yxatdan o'tgach, login sahifasiga otadi
    else:
        form = UserCreationForm()

    # Agar xatolik bo'lsa yoki GET so'rovi bo'lsa, xuddi shu sahifa qaytadi
    return render(request, 'register.html', {'form': form})


# login_url qo'shildi: tizimga kirmagan bo'lsa, avtomatik 'login' urlga otadi
@login_required(login_url='login')
def dashboard(request):
    return render(request, "main.html")