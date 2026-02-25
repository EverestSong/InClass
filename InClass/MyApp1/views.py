#from cgitb import html
from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime

# Create your views here.
def index(request):
    now = datetime.now()

    return render(
        request, 
        "MyApp1/index.html", 
        {
            'content' : "Hello Django on " + now.strftime("%A, %d, %B, %y at %X")
        }
        
        )

    #html_content = "<html><head><title>Hello Django</title></head><body"
    #html_content += 
    #html_content += "</body></html>"

    #return HttpResponse(html_content)
