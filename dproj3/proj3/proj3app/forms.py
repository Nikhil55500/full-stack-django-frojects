from django import forms
from.models import student

class StudentForm(forms.Form):
    name=forms.CharField(max_length=150)
    age=forms.IntegerField()
    phone=forms.IntegerField()
    address=forms.CharField(max_length=150)
    marks=forms.IntegerField()

    def clean_name(self):
        name = self.cleaned_data['name']
        if ord(name[0])>=49  and ord(name[0])<=57:
            raise forms.ValidationError("name should starts with character not a number")
        return name
    
    def clean_age(self):
        age = self.cleaned_data['age']
        if age<=0:
            raise forms.ValidationError("Age must be only positive")
        return age
    
class StudentForm(forms.ModelForm):
    class Meta:
        model = student
        fields = "__all__"   
    
    # def clean_phone(self):
    #     phone = self.cleaned_data['phone']
    #     if len(phone)>10 and len(phone)<10:
    #         raise forms.ValidationError("Phone number must be 10 digit")
    #     return phone