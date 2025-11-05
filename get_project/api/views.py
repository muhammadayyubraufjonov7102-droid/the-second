from django.shortcuts import render

from django.http import JsonResponse

def get_data(request):
    data = {
        "name": "Muhammadayyub",
        "course": "Django asoslari",
        "score": "Junior",
    }
    return JsonResponse(data)
