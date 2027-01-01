from django.shortcuts import render

def home(request):
    context = {
        'name': 'Tafim',
        'bio': 'Modern AI Powered Fullstack Developer in Training',
        'skills': ['Python', 'Django', 'HTML5', 'CSS3', 'Git & GitHub'],
    }
    return render(request, 'home.html', context)

def projects(request):
    context = {
        'project_list': [
            {
                'title': 'বিদ্যুৎ বিল ক্যালকুলেটর',
                'description': 'ধাপে ধাপে (slab) রেটে ডিমান্ড চার্জ ও VAT সহ বিদ্যুৎ বিল হিসাব করার প্রোগ্রাম।',
                'tech': 'Python (if/elif, f-string)'
            },
            {
                'title': 'ATM মেশিন সিমুলেটর',
                'description': 'ব্যালেন্স চেক, টাকা জমা এবং উত্তোলনের লজিক দিয়ে তৈরি কনসোল অ্যাপ।',
                'tech': 'Python (Loop, Condition)'
            },
            {
                'title': 'বাস টিকিট কাউন্টার',
                'description': 'সিট বুকিং এবং ভাড়া হিসাব করার জন্য তৈরি ইন্টারঅ্যাক্টিভ টিকিট সিস্টেম।',
                'tech': 'Python (List, Dictionary)'
            },
        ]
    }
    return render(request, 'projects.html', context)

def contact(request):
    context = {
        'email': 'your.email@example.com',
        'github': 'https://github.com',
    }
    return render(request, 'contact.html', context)
