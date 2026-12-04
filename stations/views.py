from django.shortcuts import render

# Create your views here.



def willkommen(request):
    context: dict[str, str] = {"eins": "Willkommen im Labor",
                               "zwei": "Dies ist ein interaktives Labor"
                               }
    
    return render(request, 'stations/willkommen.html', context)
