from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def dashboard(request):
    """
    Project Control Dashboard for authenticated users.
    """
    return render(request, 'users/dashboard.html')
