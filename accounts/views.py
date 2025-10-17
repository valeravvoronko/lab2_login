from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.contrib import messages

def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Учётная запись создана! Теперь войдите.")
            return redirect("login")
        messages.error(request, "Проверьте форму: есть ошибки.")
    else:
        form = UserCreationForm()
    return render(request, "accounts/signup.html", {"form": form})

@login_required
def profile(request):
    return render(request, "accounts/profile.html")
