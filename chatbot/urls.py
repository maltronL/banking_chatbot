from django.urls import path
from . import views

urlpatterns = [
    path('sms/', views.sms_webhook, name='sms_webhook'), ### This is the address we are going to use with Twilio, 
# look for "sms webhook" or "Message comes in" (In Twilio Console>> Under Phone Numbers)
]