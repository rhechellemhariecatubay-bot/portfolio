from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from .forms import ContactForm


def index(request):
    """Main portfolio page."""
    form = ContactForm()

    skills = [
        {'name': 'Python', 'level': 85, 'icon': '🐍'},
        {'name': 'Django', 'level': 70, 'icon': '🌐'},
        {'name': 'HTML/CSS', 'level': 80, 'icon': '🎨'},
        {'name': 'JavaScript', 'level': 65, 'icon': '⚡'},
        {'name': 'SQL', 'level': 60, 'icon': '🗄️'},
        {'name': 'Git', 'level': 70, 'icon': '🔧'},
    ]

    certifications = [
        {
            'title': 'Python Skill Up',
            'issuer': 'GeeksforGeeks × NationSkillUp',
            'year': '2024',
            'description': 'Completed Python fundamentals covering data types, control flow, functions, OOP and more.',
            'image': 'portfolio/images/certificate.jpg',
        },
        {
            'title': 'Python Fundamentals',
            'issuer': 'Online Course',
            'year': '2024',
            'description': 'Comprehensive Python fundamentals course covering core programming concepts.',
            'image': None,
        },
        {
            'title': 'Django Basics & Web Development',
            'issuer': 'Web Development Tutorials',
            'year': '2024',
            'description': 'Hands-on Django framework training including MVC architecture, ORM, and REST APIs.',
            'image': None,
        },
    ]

    projects = [
        {
            'title': 'Portfolio Website',
            'tech': ['Django', 'Python', 'HTML/CSS'],
            'description': 'A professional portfolio website built with Django framework showcasing skills and projects.',
            'icon': '💼',
        },
        {
            'title': 'Python Data Scripts',
            'tech': ['Python', 'Pandas', 'CSV'],
            'description': 'Collection of Python scripts for data processing, automation, and analysis tasks.',
            'icon': '🐍',
        },
        {
            'title': 'Web App with Django',
            'tech': ['Django', 'SQLite', 'Bootstrap'],
            'description': 'A CRUD web application built using Django demonstrating full-stack development skills.',
            'icon': '🌐',
        },
    ]

    context = {
        'form': form,
        'skills': skills,
        'certifications': certifications,
        'projects': projects,
    }
    return render(request, 'portfolio/index.html', context)


def contact(request):
    """Handle contact form submission."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': True, 'message': 'Message sent successfully!'})
            messages.success(request, 'Your message has been sent successfully!')
            return redirect('index')
        else:
            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'success': False, 'errors': form.errors})
    return redirect('index')
