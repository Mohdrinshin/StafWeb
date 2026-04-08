from django import forms
from Course_details.models import *

class RegisterForm(forms.ModelForm):

    class Meta:

        model = User

        fields = ['email','password']

        widgets = {

            "email" : forms.EmailInput(attrs={"class":"w-full px-4 py-3 border border-gray-200 rounded-lg bg-gray-50 text-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm",
               "placeholder":"admin@gtec.edu"}),

            "password" : forms.PasswordInput(attrs={'class':'w-full px-4 py-3 border border-gray-200 rounded-lg bg-gray-50 text-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm',
               "placeholder":'Enter password'})
        }

class LoginForm(forms.Form):

    email = forms.EmailField(max_length=100, widget=forms.EmailInput(
        attrs={"class":"w-full px-4 py-3 border border-gray-200 rounded-lg bg-gray-50 text-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm",
               "placeholder":"admin@gtec.edu"}
    ))

    password = forms.CharField(max_length=100 , widget=forms.PasswordInput(
        attrs={'class':'w-full px-4 py-3 border border-gray-200 rounded-lg bg-gray-50 text-gray-700 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm',
               "placeholder":'Enter password'}
    ))


class CourseForm(forms.ModelForm):

    class Meta:

        # model = CourseModel

        fields = '__all__'