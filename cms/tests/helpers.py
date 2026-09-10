from wagtail.models import Page, Site

from cms.models import HomePage


def make_home(title="Africa Islamic Finance and Social Development Initiative", slug="home"):
    """Replace Wagtail's stock welcome page with a HomePage at the site root.

    Wagtail's initial migration ships a plain Page at slug "home"; it has to go
    before ours can claim that slug, and the default Site has to stop pointing
    at it first.
    """
    root = Page.objects.get(depth=1)
    site = Site.objects.get(is_default_site=True)

    site.root_page = root
    site.save()
    Page.objects.filter(depth=2).delete()

    home = HomePage(title=title, slug=slug, intro="<p>Lorem ipsum dolor sit amet.</p>")
    root.add_child(instance=home)
    home.save_revision().publish()

    site.root_page = home
    site.save()
    return home
