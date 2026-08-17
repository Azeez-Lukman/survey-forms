from django import forms
from .models import SurveyResponse


class SurveyResponseForm(forms.ModelForm):
    class Meta:
        model = SurveyResponse
        fields = ['full_name', 'email', 'age', 'rating', 'comments']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition duration-200 outline-none text-slate-800 placeholder-slate-400 bg-slate-50 focus:bg-white',
                'placeholder': 'e.g. Jane Doe'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition duration-200 outline-none text-slate-800 placeholder-slate-400 bg-slate-50 focus:bg-white',
                'placeholder': 'e.g. jane@example.com'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition duration-200 outline-none text-slate-800 placeholder-slate-400 bg-slate-50 focus:bg-white',
                'placeholder': 'e.g. 25',
                'min': '1',
                'max': '120'
            }),
            'rating': forms.Select(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition duration-200 outline-none text-slate-800 bg-slate-50 focus:bg-white cursor-pointer'
            }),
            'comments': forms.Textarea(attrs={
                'class': 'w-full px-4 py-3 rounded-xl border border-slate-300 focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500 transition duration-200 outline-none text-slate-800 placeholder-slate-400 bg-slate-50 focus:bg-white',
                'placeholder': 'Share your thoughts with us...',
                'rows': 4
            }),
        }
        labels = {
            'full_name': 'Full Name',
            'email': 'Email Address',
            'age': 'Age',
            'rating': 'Overall Satisfaction',
            'comments': 'Feedback & Comments',
        }

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is not None and (age < 1 or age > 120):
            raise forms.ValidationError("Please enter a realistic age between 1 and 120.")
        return age
