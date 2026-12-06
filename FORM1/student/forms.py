from django import forms
from django.core import validators
# creating forms using djangio API
# form module me se Form class ko import karo
# class Registration(forms.Form):
#     first_name = forms.CharField()
#     last_name = forms.CharField()
#     email = forms.EmailField()
# class login(forms.Form):
#     email = forms.CharField()
#     password = forms.CharField(widget=forms.PasswordInput())
GENDER_CHOICES = [
    ('M' , 'male'),
    ('F' , 'Female'),
    ('O' , 'other'),
]
INTEREST_CHOICES = [
    ('Django' , 'Django'),
    ('Node' , 'Node'),
    ('Flask' , 'Flask'),
    ('SpringBoot' , 'SpringBoot'),
]

# class Demo(forms.Form) :
#     # basic feilds
#     first_name = forms.CharField()
#     last_name = forms.CharField()
#     pin_code = forms.IntegerField()

    # # additional feilds
    # age = forms.FloatField()
    # date_of_birth = forms.DateField()
    # appointment_time = forms.TimeField()
    # is_subscribed = forms.BooleanField()
    # agree_feilds = forms.NullBooleanField() # three posible values

    # # choices feild

    # gender = forms.ChoiceField(choices=GENDER_CHOICES)
    # interest = forms.MultipleChoiceField(choices=INTEREST_CHOICES)

    # # file and url feilds
    # profile_image = forms.ImageField()
    # resume = forms.FileField()
    # website = forms.URLField(
    #     widget = forms.URLInput(
    #         attrs={'placeholder' : 'www.example.com'}
    #     )
    # )

    # # other specialised feilds
    # phone_number = forms.RegexField( regex=r'^(\+91)?[6-9]\d{9}$')
    # password = forms.CharField(widget=forms.PasswordInput())
    # slug = forms.SlugField()  
    # ip_address = forms.GenericIPAddressField()
    # rating = forms.DecimalField()



# class Demo(forms.Form) :
#     # basic feilds
#     first_name = forms.CharField()
#     last_name = forms.CharField()
#     pin_code = forms.IntegerField()

#     def clean_first_name(self) :
#         name = self.cleaned_data['first_name']
#         if len(name) <4 :
#             raise forms.ValidationError("name is not correct")
#         else :
#             return name


# using custom validators 

def end_with_d(value) :
    if value[0]!='d' :
        raise forms.ValidationError('it should end with  d')

class Demo(forms.Form) :
    # basic feilds
    first_name = forms.CharField(validators=[validators.MaxLengthValidator(10) ,
      validators.MinLengthValidator(3)])
    # last_name = forms.CharField(validators=[end_with_d])
    last_name = forms.CharField()
    pin_code = forms.IntegerField()
