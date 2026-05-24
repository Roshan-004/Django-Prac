from django import forms
from app.models import *

class TopicModelForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = '__all__'
        
class WebpageModelForm(forms.ModelForm):
    class Meta:
        model = Webpage
        fields = '__all__'
    re_enter_email = forms.EmailField()
    botcatcher = forms.CharField(widget = forms.HiddenInput,required = False)    
    def clean_botcatcher(self):
        botcatcher = self.cleaned_data['botcatcher']
        if len(botcatcher) > 0:
            raise forms.ValidationError('bot catched')

    def clean(self):
        e = self.cleaned_data['email']
        re = self.cleaned_data['re_enter_email']
        if e != re:
            raise forms.ValidationError('emails not matched')
        

