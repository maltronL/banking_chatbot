from django.shortcuts import render
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from twilio.twiml.messaging_response import MessagingResponse
from .chatbot import BankingChatbot
from .data_loader import load_data
from django.conf import settings
import os

# Initialize chatbot as None
chatbot = None

def initialize_chatbot():
    global chatbot #Makes the chatbot accessible everywhere
    data_path = os.path.join(settings.BASE_DIR, 'data', 'greetings.json')
    try:
        data = load_data(data_path)
        chatbot = BankingChatbot(data)
    except Exception as e: #Returns error if we are unable to load the data
        print(f"Error loading data: {str(e)}")
        chatbot = None

# Initialize chatbot on module import
initialize_chatbot()

@csrf_exempt
def sms_webhook(request):
    if request.method == 'POST': #Method to post the message
        user_message = request.POST.get('Body', '').lower()
        resp = MessagingResponse()

        if chatbot is None:
            resp.message("Sorry, the chatbot is currently unavailable. Please try again later.") #When there is no data loaded 
        else:
            bot_response = chatbot.get_response(user_message)
            resp.message(bot_response)

        return HttpResponse(str(resp))
    else:
        return HttpResponse("Method not allowed", status=405)

def reload_data(request):
    if request.method == 'POST':
        initialize_chatbot() #Tries to load the data again if first try was not successful
        return HttpResponse("Data reloaded successfully") 
    else:
        return HttpResponse("Method not allowed", status=405) #Web error, will implement more error handling logic