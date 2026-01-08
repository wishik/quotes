from django.shortcuts import render
import json
import os
import random 

# Create your views here.

def home(request):
    return render(request, "home.html")

def quote(request):
    json_data = open(f"{os.getcwd()}/quote_app/data.json")
    data = json.load(json_data)
    json_data.close()

    quote = random.choice(data["quotes"])
    return render(request, "quote.html", quote)