from core.models import Student
from django import forms
class RegistrationForm(forms.ModelForm) :
    confirm_phone = forms.CharField(max_length=10)
    class Meta :
        model = Student
        fields = '__all__'
    def clean_name(self):
        data = self.cleaned_data["name"]
        if not all((char.isalpha() or char.isspace()) for char in data) :
            raise forms.ValidationError("numbers and special characters are not allowed")        
        return data
    def clean_email(self):
        data = self.cleaned_data["email"]
        qs = Student.objects.filter(email = data)
        if self.instance.pk :
            qs = qs.exclude(pk = self.instance.pk)
        if qs.exists() :
            raise forms.ValidationError("user already exists")
        return data
    def clean_age(self):
        data = self.cleaned_data["age"]
        if data < 10 or data > 30 :
            raise forms.ValidationError("you are not eligible")                
        return data
    def clean(self):
        cleaned_data = super().clean()
        phone = cleaned_data.get('phone')
        confirm_phone = cleaned_data.get('confirm_phone')
        if phone and confirm_phone :
            if phone!=confirm_phone :
                raise forms.ValidationError("phone mismatch")
    
    