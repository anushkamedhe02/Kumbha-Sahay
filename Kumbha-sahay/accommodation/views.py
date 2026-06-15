from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Accommodation, Booking


def booking(request):
    return render(request, 'accommodation/booking.html')


def list_by_type(request, type):
    type_lower = type.lower()
    accommodations = Accommodation.objects.filter(type=type_lower)
    return render(request, 'accommodation/list.html', {'accommodations': accommodations, 'type': type})


def book_accommodation(request, pk):
    acc = get_object_or_404(Accommodation, pk=pk)
    # Prevent staff/admin users from creating bookings through user-facing form
    if request.user.is_authenticated and request.user.is_staff:
        messages.info(request, 'Administrators cannot create bookings from the public booking form. Use the admin site to manage records.')
        return redirect('accounts:admin_dashboard')
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        check_in = request.POST.get('check_in')
        check_out = request.POST.get('check_out')
        guests = request.POST.get('guests') or 1

        booking = Booking.objects.create(
            accommodation=acc,
            name=name,
            email=email,
            phone=phone,
            check_in=check_in,
            check_out=check_out,
            guests=int(guests),
            status='pending'
        )
        # decrement availability if possible
        try:
            if acc.available and int(acc.available) > 0:
                acc.available = int(acc.available) - 1
                acc.save()
        except Exception:
            pass

        # send confirmation email (console backend)
        try:
            from django.core.mail import send_mail
            from django.conf import settings
            send_mail(
                'Booking Received',
                f'Hello {booking.name},\n\nYour booking (ID: {booking.id}) for {acc.name} has been received. We will contact you for confirmation.',
                settings.DEFAULT_FROM_EMAIL,
                [booking.email],
                fail_silently=True,
            )
        except Exception:
            pass

        return redirect('accommodation:booking_success', booking_id=booking.id)

    return render(request, 'accommodation/book_form.html', {'accommodation': acc})


def booking_success(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id)
    return render(request, 'accommodation/booking_success.html', {'booking': booking})
