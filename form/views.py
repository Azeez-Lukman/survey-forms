from django.shortcuts import render, redirect
from django.contrib import messages
from .models import SurveyResponse
from .forms import SurveyResponseForm


def survey_create(request):
    """
    View function to handle displaying and processing the survey form.
    """
    if request.method == 'POST':
        form = SurveyResponseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Your survey response has been submitted successfully.')
            return redirect('form:survey_list')
        else:
            messages.error(request, 'Please correct the errors in the form below.')
    else:
        form = SurveyResponseForm()

    return render(request, 'form/survey_form.html', {'form': form})


def survey_list(request):
    """
    View function to retrieve and display all submitted survey responses.
    """
    responses = SurveyResponse.objects.all().order_by('-created_at')
    return render(request, 'form/survey_list.html', {'responses': responses})

