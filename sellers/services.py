from django.utils import timezone
from notifications.models import Notification


def accept_work_order(work, seller):
    work.work_status = work.ACCEPTED
    work.accepted_at = timezone.now()
    work.save()

    # Notify customer
    if work.customer_booking_id:
        Notification.objects.create(
            recipient=work.customer_booking_id.user.user,
            message=(
                f"Good news! Your service request for '{work.customer_booking_id.car_name}' "
                f"has been accepted by seller {seller.Name}. Work will begin soon."
            ),
            notification_type='status_update'
        )


def reject_work_order(work, reason, seller):
    work.work_status = work.REJECTED
    work.rejection_reason = reason
    work.save()

    # Notify customer
    if work.customer_booking_id:
        Notification.objects.create(
            recipient=work.customer_booking_id.user.user,
            message=(
                f"Your service request for '{work.customer_booking_id.car_name}' "
                f"was declined by the seller. Reason: {work.rejection_reason}. "
                f"Please contact us for reassignment."
            ),
            notification_type='work_rejected'
        )
