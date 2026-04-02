from django.shortcuts import render
from .models import Issue

def home(request):
    return render(request, 'home.html')


def report(request):
    if request.method == 'POST':
        issue_type = request.POST.get('issue_type')
        description = request.POST.get('description')
        image = request.FILES.get('image')

        Issue.objects.create(
            issue_type=issue_type,
            description=description,
            image=image
        )

        return render(request, 'report.html', {'success': True})

    return render(request, 'report.html')


def track(request):
    issues = Issue.objects.all().order_by('-created_at')
    return render(request, 'track.html', {'issues': issues})