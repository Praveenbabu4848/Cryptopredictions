from django.shortcuts import render,redirect
from . models import chart
from django.contrib.auth.decorators import login_required
from users.forms import FeedbackForm

@login_required(login_url='/account')
def charts(request):
    form = FeedbackForm()
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user  # Automatically assign the logged-in user
            feedback.save()
            return redirect('charts')
    chart_list=chart.objects.order_by('-priority')
    context={'chart' : chart_list , 'form' :form}
    return render(request, 'lchart.html',context)