from django.shortcuts import render

from applitravel.models import Voyage

def voyages(request):
    lesVoyages =Voyage.objects.all()

    return render(
        request,
        'applitravel/voyages.html',
        {'voyages': lesVoyages},
    )