from django.shortcuts import render, redirect
from .models import Donor, BloodRequest, Contact

# Donor List search
def donor_list(request):
    donors = Donor.objects.all()

    city = request.GET.get('city')
    blood_group = request.GET.get('blood_group')

    # 🔍 Filters
    if city:
        donors = donors.filter(city__icontains=city)

    if blood_group:
        donors = donors.filter(blood_group=blood_group)

    # 🩸 Blood group list
    blood_groups = ['A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-']

    context = {
        'donors': donors,
        'blood_groups': blood_groups
    }

    return render(request, 'blood/donor_list.html', context)

# Create Donor
def donor_create(request):
    if request.method == "POST":
        age = request.POST.get('age')
        age = int(age) if age else None

        Donor.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            phone=request.POST.get('phone'),
            blood_group=request.POST.get('blood_group'),
            city=request.POST.get('city'),
            age=age,
        )
        return redirect('donor_list')

    return render(request, 'blood/donor_form.html')


# 🆘 Request List

def request_list(request):
    requests = BloodRequest.objects.all().order_by('-created_at')

    city = request.GET.get('city')
    blood_group = request.GET.get('blood_group')

    if city:
        requests = requests.filter(city__icontains=city)

    if blood_group:
        requests = requests.filter(blood_group=blood_group)

    context = {
        'requests': requests
    }

    return render(request, 'blood/request_list.html', context)

# Create Request
def request_create(request):
    if request.method == "POST":
        contact = request.POST.get('contact')
        units = request.POST.get('units_required')

        if not contact:
            requests = BloodRequest.objects.all()
            return render(request, 'blood/request_form.html', {
                'error': 'Contact number is required',
                'requests': requests
            })

        if not units:
            requests = BloodRequest.objects.all()
            return render(request, 'blood/request_form.html', {
                'error': 'Units required is required',
                'requests': requests
            })

        BloodRequest.objects.create(
            patient_name=request.POST.get('patient_name'),
            blood_group=request.POST.get('blood_group'),
            city=request.POST.get('city'),
            hospital=request.POST.get('hospital'),
            contact=contact,
            units_required=int(units),
        )

        return redirect('request_list')

    return render(request, 'blood/request_form.html')

# contact 
def contact_page(request):
    if request.method == "POST":
        print(request.POST) 

        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if not name or not email or not subject or not message:
            return render(request, 'website/contact.html', {
                'error': 'All fields are required'
            })

        Contact.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return render(request, 'website/contact.html', {
            'success': 'Message sent successfully!'
        })

    return render(request, 'website/contact.html')