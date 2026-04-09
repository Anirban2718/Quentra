from .models import Category
from assignments.models import SocialLink


def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)


def get_social_links(request):
    social_links = SocialLink.objects.all()
    return dict(social_links=social_links)


def get_account_type(request):
    user = getattr(request, 'user', None)
    account_type = None

    if user and user.is_authenticated:
        if user.is_superuser:
            account_type = 'Admin'
        elif user.is_staff:
            account_type = 'Staff'
        else:
            account_type = 'Member'

    return {'account_type': account_type}
