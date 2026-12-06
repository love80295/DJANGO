from django import forms
from check.models import Student
class Registration(forms.ModelForm) :
    confirm_password = forms.CharField(widget=forms.PasswordInput , label="confirm password")
    class Meta:
        model = Student
        fields = '__all__'
        #confirm_password =
    def clean_name(self):
        data = self.cleaned_data["name"]
        if len(data.strip())<3 :
            raise forms.ValidationError("minimum 3 characters are require")
        return data
    def clean_roll_number(self):
        data = self.cleaned_data["roll_number"]
        if len(str(data)) < 4 :
            raise forms.ValidationError("roll number must be 4 length long")
        return data
    def clean_age(self):
        data = self.cleaned_data["age"]
        if data < 18 or data > 30 :
            raise forms.ValidationError("age is not correct")
        return data
    def clean_password(self):
        data = self.cleaned_data["password"]
        if len(data) < 8 : 
            raise forms.ValidationError("minimum 8 length of characters are require")
        return data
    def clean(self) : 
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password :
            if password!=confirm_password :
                raise forms.ValidationError("password mismatch")
        return cleaned_data
    def clean_email(self):
        email = self.cleaned_data["email"]
        if Student.objects.filter(email__iexact = email).exists() :
            raise forms.ValidationError("email already register")
        return email
    
    
        
        
         