from django.shortcuts import render

# Create your views here.

def home(request):
    return render(request, 'home.html')

def menu(request):
    raw_items = [
        {'name': 'কাচ্চি বিরিয়ানি', 'price': 320, 'available': True, 'icon': '🍛', 'description': 'খাসির মাংস, আলু ও সুগন্ধি চাল'},
        {'name': 'চিকেন রোস্ট', 'price': 180, 'available': True, 'icon': '🍗', 'description': 'শাহী মসলায় রান্না করা মোলায়েম রোস্ট'},
        {'name': 'বিফ তেহারি', 'price': 220, 'available': False, 'icon': '🍲', 'description': 'সরিষার তেলে রান্না ঐতিহ্যবাহী তেহারি'},
        {'name': 'মোরগ পোলাও', 'price': 260, 'available': True, 'icon': '🍖', 'description': 'দেশি মুরগি ও চিনিগুঁড়া চালের পোলাও'},
        {'name': 'বোরহানি', 'price': 60, 'available': True, 'icon': '🥛', 'description': 'পুদিনা ও টক দইয়ের শাহী পানীয়'},
        {'name': 'ফিরনি', 'price': 80, 'available': True, 'icon': '🍮', 'description': 'জাফরান ও পেস্তা বাদাম দেওয়া মিষ্টান্ন'},
    ]

    menu_items = []
    available_count = 0

    for item in raw_items:
        offer_price = int(item['price'] * 0.90)
        if item['available']:
            available_count += 1
        
        menu_items.append({
            'name': item['name'],
            'original_price': item['price'],
            'offer_price': offer_price,
            'available': item['available'],
            'icon': item['icon'],
            'description': item['description'],
            'is_best_offer': False,
        })

    # বোনাস: সবচেয়ে কম দামের খাবার বের করা (বোরহানি ৳54)
    lowest_price = 0
    if menu_items:
        cheapest_item = min(menu_items, key=lambda x: x['offer_price'])
        cheapest_item['is_best_offer'] = True
        lowest_price = cheapest_item['offer_price']

    context = {
        'menu_items': menu_items,
        'total_items': len(menu_items),
        'available_items': available_count,
        'sold_out_items': len(menu_items) - available_count,
        'lowest_price': lowest_price,
    }
    return render(request, 'menu.html', context)

def contact(request):
    context = {
        'address': 'বাড়ি ১২, রোড ৫, ধানমন্ডি, ঢাকা',
        'phone': '০১৭০০-০০০০০০',
        'hours': 'প্রতিদিন দুপুর ১২:০০ – রাত ১১:০০',
    }
    return render(request, 'contact.html', context)
