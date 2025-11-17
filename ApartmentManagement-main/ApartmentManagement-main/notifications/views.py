from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.utils import timezone
from django.contrib import messages
from .models import Notification, NotificationPreference


@login_required
def notification_list(request):
    """View for listing user notifications"""
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')
    
    context = {
        'notifications': notifications,
    }
    return render(request, 'notifications/notification_list.html', context)


@login_required
def mark_notification_read(request, pk):
    """Mark a notification as read"""
    notification = get_object_or_404(Notification, pk=pk, user=request.user)
    notification.is_read = True
    notification.save()
    
    # If notification has a link, redirect to it
    if notification.link:
        return redirect(notification.link)
    
    # Otherwise, redirect back to notifications list
    return redirect('notification_list')


@login_required
def mark_all_read(request):
    """Mark all notifications as read"""
    Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)
    return redirect('notification_list')


@login_required
def get_unread_count(request):
    """API endpoint to get unread notification count"""
    count = Notification.objects.filter(user=request.user, is_read=False).count()
    return JsonResponse({'count': count})


@login_required
def get_recent_notifications(request):
    """API endpoint to get recent notifications"""
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')[:5]
    
    # Serialize notifications to JSON
    data = []
    for notification in notifications:
        data.append({
            'id': notification.id,
            'title': notification.title,
            'message': notification.message,
            'type': notification.notification_type,
            'is_read': notification.is_read,
            'link': notification.link,
            'created_at': notification.created_at.strftime('%d.%m.%Y %H:%M'),
        })
    
    return JsonResponse({'notifications': data})


@login_required
def ajax_notification_list(request):
    """AJAX endpoint for notification list used in topbar"""
    notifications = Notification.objects.filter(user=request.user).order_by('-created_at')[:10]
    
    # Serialize notifications to JSON
    data = []
    for notification in notifications:
        data.append({
            'id': notification.id,
            'title': notification.title,
            'message': notification.message,
            'type': notification.notification_type,
            'is_read': notification.is_read,
            'link': notification.link,
            'created_at': notification.created_at.strftime('%d.%m.%Y %H:%M'),
            'icon': notification.get_icon(),
        })
    
    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()
    
    return JsonResponse({
        'notifications': data,
        'unread_count': unread_count,
        'success': True
    })


@login_required
def notification_preferences(request):
    """View for managing notification preferences"""
    preferences, created = NotificationPreference.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        # Update preferences
        preferences.email_notifications = request.POST.get('email_notifications') == 'on'
        preferences.sms_notifications = request.POST.get('sms_notifications') == 'on'
        preferences.push_notifications = request.POST.get('push_notifications') == 'on'
        preferences.payment_notifications = request.POST.get('payment_notifications') == 'on'
        preferences.announcement_notifications = request.POST.get('announcement_notifications') == 'on'
        preferences.complaint_notifications = request.POST.get('complaint_notifications') == 'on'
        preferences.package_notifications = request.POST.get('package_notifications') == 'on'
        preferences.maintenance_notifications = request.POST.get('maintenance_notifications') == 'on'
        preferences.security_notifications = request.POST.get('security_notifications') == 'on'
        preferences.weekend_notifications = request.POST.get('weekend_notifications') == 'on'
        preferences.digest_frequency = request.POST.get('digest_frequency', 'immediately')

        # Time preferences
        if request.POST.get('quiet_hours_start'):
            preferences.quiet_hours_start = request.POST.get('quiet_hours_start')
        if request.POST.get('quiet_hours_end'):
            preferences.quiet_hours_end = request.POST.get('quiet_hours_end')

        preferences.save()
        messages.success(request, 'Bildirim tercihleriniz güncellendi.')

    context = {
        'preferences': preferences,
    }
    return render(request, 'notifications/notification_preferences.html', context)
