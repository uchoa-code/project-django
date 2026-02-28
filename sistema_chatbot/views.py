from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json

def home(request):
    return render(request, 'app/home.html')


@csrf_exempt
def chat_response(request):
    if request.method == "POST":
        data = json.loads(request.body)
        message = data.get("message", "").lower()

        if any(word in message for word in ["pc", "computador", "lento", "mouse", "teclado"]):
            categoria = "Computador"

        elif any(word in message for word in ["impressora", "imprimir", "toner"]):
            categoria = "Impressora"

        elif any(word in message for word in ["internet", "rede", "wifi"]):
            categoria = "Rede"

        else:
            categoria = "Outros"

        resposta = f"O seu chamado é da classe {categoria}"

        return JsonResponse({"reply": resposta})
