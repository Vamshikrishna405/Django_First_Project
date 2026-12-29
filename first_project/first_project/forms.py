from django import forms

class ProfileForm(forms.Form):
    name = forms.CharField(max_length=20)
    emmail = forms.EmailField(max_length=50)
    phone = forms.CharField(max_length=15,required=False)
    age = forms.IntegerField(min_value=18,max_value=65)
    password = forms.CharField(max_length=18,widget=forms.PasswordInput)
