from django.shortcuts import render,redirect
from django.http import HttpResponse
from .forms import AppointmentForm
# Create your views here.
def Home(request):
    return render(request,'home.html')

def About(request):
    return render(request,'about.html')

def Header(request):
    return render(request,'header.html')

def Footer(request):
    return render(request,'footer.html')

def Main(request):
    return render(request,'main.html')











def appointment(request):

    if request.method=="POST":

        form=AppointmentForm(request.POST)


        if form.is_valid():

            form.save()

            return redirect('success')


    else:

        form=AppointmentForm()


    return render(request,
                  'appointment.html',
                  {
                  'form':form
                  })
def success(request):

    return render(request,'success.html')