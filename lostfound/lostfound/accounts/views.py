from django.shortcuts import render, redirect
from django.contrib.auth import login
from ..accounts.forms import SignUpForm as ProjectSignUpForm


def signup(request):
    if request.method == 'POST':
        form = ProjectSignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('items:item_list')
    else:
        form = ProjectSignUpForm()
    return render(request, 'registration/signup.html', {'form': form})
