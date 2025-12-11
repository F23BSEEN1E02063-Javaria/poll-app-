from django.shortcuts import render , redirect, get_object_or_404
from .models import Poll, Option
from django.shortcuts import get_object_or_404
# Create your views here.
def home(request):
    polls=Poll.objects.all()
    return render(request,'home.html', {'polls':polls})

def create_poll(request):
    if request.method=='POST':
        question=request.POST['question']
        poll=Poll.objects.create(question=question)
        if 'options' in request.POST:
            options=request.POST.getlist('options')
            for option_text in options:
                poll.options.create(poll=poll , option_text=option_text)
        return redirect('home')
    return render(request,'create_poll.html')
        

def poll_detail(request, poll_id):
    poll= get_object_or_404(Poll,id=poll_id)
    if request.method == 'POST':
        option_id=request.POST['option']
        selected_option = poll.options.get(id=option_id)
        selected_option.votes += 1
        selected_option.save()
        return redirect('poll_detail', poll_id=poll.id)
    return render(request, 'poll_detail.html', {'poll': poll})
