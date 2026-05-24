from django import forms

g = [('MALE','male'),['FEMALE','female']]

def check_for_m(value):
    if value.lower()[0] == 'm':
        raise forms.ValidationError("Starts with m")

def check_for_len(value):
    if len(value) < 5 :
        raise forms.ValidationError("len is more than 5")
    

class ContactForm(forms.Form):
    name = forms.CharField(validators=[check_for_m,check_for_len])
    age = forms.IntegerField()
    email = forms.EmailField(validators=[check_for_m])
    address = forms.CharField(widget=forms.Textarea(attrs={'cols':5,'rows':5}))
    DOB = forms.DateField()
    gender = forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    password = forms.CharField(widget=forms.PasswordInput)
    course = forms.MultipleChoiceField(choices=[['python','python'],('SQL','SQL'),['web','web']])