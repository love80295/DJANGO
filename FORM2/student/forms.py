from django import forms
from student.models import profile
# using model form
class Demo(forms.ModelForm) :
    class Meta :
        model = profile
        fields = ['name' , 'email' , 'password']
        # want to customise you labels -->
        labels = {'name' : 'enter your name'}
        # want to customise error messeges
        error_messages = {
            'email' : {
                'required' : 'email is required'
            }
        }
        # want to add widgets 
        widgets = {
            'password' : forms.PasswordInput
        }