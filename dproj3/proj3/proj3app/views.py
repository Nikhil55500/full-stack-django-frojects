from django.shortcuts import render
from proj3app.forms import StudentForm

# Create your views here.
def forms(request):
    form=StudentForm()
    if request.method=='POST':
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            print('validation success')
    return render(request,'forms.html',{'form':form})
