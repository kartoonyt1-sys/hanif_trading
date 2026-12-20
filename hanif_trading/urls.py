
from types import SimpleNamespace

from django.conf import settings
from django.contrib import admin
from django.urls import include, path
from django.conf.urls.static import static
from django.views.generic import TemplateView

from wagtail.admin import urls as wagtailadmin_urls
from wagtail.documents import urls as wagtaildocs_urls
from wagtail import urls as wagtail_urls

# [STRIPPED 75 bytes]
# Homepage data, supplied directly in code so the page opens
# without Wagtail and without the database.
# home_page.html itself is NOT changed.
# [STRIPPED 75 bytes]
def _bi(**fields):
    """Object with bilingual fields: name, name_fa, name_en."""
    obj = SimpleNamespace()
    for name, (fa, en) in fields.items():
        setattr(obj, name, fa)
        setattr(obj, name + "_fa", fa)
        setattr(obj, name + "_en", en)
        setattr(obj, name + "_dari", fa)
        setattr(obj, name + "_english", en)
    return obj

def _rel(items):
    """Mimics a related manager: template calls .all on it."""
    return SimpleNamespace(all=lambda items=items: items)

def _page():
    page = _bi(
        hero_eyebrow=("تجارت • ترانزیت • حمل‌ونقل", "Trade • Transit • Transport"),
        hero_title_line1=("حنیف ایماق", "Hanif Aimaq"),
        hero_title_line2=("تجارت و ترانزیت افغانستان", "Afghanistan Trade & Transit"),
        hero_tagline=(
            "حنیف ایماق خدمات ترانزیت، ترخیص گمرکی، حمل‌ونقل و تجارت واردات و صادرات را به‌صورت یکپارچه ارائه می‌دهد؛ با تکیه بر موقعیت راهبردی بندر حیرتان، دروازه اصلی افغانستان به آسیای میانه.",
            "Hanif Aimaq delivers transit, customs clearance, transportation and import-export trade as one coordinated service — built on Hairatan's position as Afghanistan's main gateway to Central Asia.",
        ),
        hero_description=(
            "حمل‌ونقل، ترانزیت و تجارت بین افغانستان، آسیای میانه، چین، ایران و روسیه، سریع، امن و شفاف.",
            "Transport, transit and trade between Afghanistan, Central Asia, China, Iran and Russia, fast, safe and transparent.",
        ),
        hero_button1_text=("خدمات ما", "Our Services"),
        about_label=("درباره ما", "About Us"),
        about_title=("شرکت تجارتی حنیف ایماق", "Hanif Aimaq Trading Company"),
        about_body=(
            "<p>شرکت ترانزیتی، بارچالانی و تجارتی حنیف ایماق یک شرکت رسمی و ثبت‌شده است که در بندر حیرتان، مرکز بلخ (مزارشریف) فعالیت می‌کند. این شرکت زیر نظر مستقیم رهبری خود — محمد حنیف ایماق (رئیس) و بسم الله ایماق (معاون رئیس) — کار حرکت کالا میان افغانستان و کشورهای آسیای میانه، روسیه و چین را ساده، سریع و قابل‌اعتماد می‌سازد. هدف ما این است که تاجران، واردکنندگان و صادرکنندگان بدون دردسر پیچیدگی‌های گمرکی و حمل‌ونقل، به بازارهای هدف خود دسترسی داشته باشند..</p>",
            "<p>Hanif Aimaq Transit, Forwarding and Trading Company is an officially registered company based at Hairatan Port, Balkh (Mazar-i-Sharif). Under the direct leadership of its founders — Mohammad Hanif Aimaq (President) and Bismullah Aimaq (Vice-President) — the company makes moving goods between Afghanistan and Central Asia, Russia and China simpler, faster and more reliable. Our goal is straightforward: let traders, importers and exporters reach their target markets without getting lost in customs and transport complexity.</p>",
        ),
        about_button_text=("بیشتر بدانید", "Learn More"),
        about_overlay_text=("شهرک بندری حیرتان، مرکز بلخ – مزارشریف، افغانستان", "Hairatan Port Town, Balkh Center – Mazar-i-Sharif, Afghanistan"),
        services_label=("خدمات", "Services"),
        services_title=("خدمات ما", "What We Do"),
        services_intro=(
            "از خرید کالا تا رساندن آن به مقصد، تمام مراحل را انجام می‌دهیم.",
            "From purchasing goods to delivering them to their destination, we handle every step.",
        ),
        routes_label=("مسیرها", "Routes"),
        routes_title=("مسیرهای ترانزیتی ما", "Our Transit Routes"),
        routes_intro=(
            "کالا را از چین و روسیه از طریق آسیای میانه به افغانستان می‌رسانیم.",
            "We move goods from China and Russia through Central Asia into Afghanistan.",
        ),
        routes_button_text=("تماس با ما", "Contact Us"),
        why_label=("چرا ما", "Why Us"),
        why_title=("چرا حنیف ایماق؟", "Why Choose Us?"),
        products_label=("محصولات", "Products"),
        products_title=("کالاهایی که انتقال می‌دهیم", "Goods We Move"),
        products_button_text=("همه محصولات", "All Products"),
        gallery_label=("گالری", "Gallery"),
        gallery_title=("گالری ما", "Our Gallery"),
        testimonials_label=("نظرات مشتریان", "Testimonials"),
        testimonials_title=("مشتریان ما چه می‌گویند", "What Our Clients Say"),
        cta_title=("بار داری؟ با ما تماس بگیر", "Have Cargo? Talk to Us"),
        cta_description=(
            "برای قیمت و معلومات مسیر، همین حالا پیام بفرست.",
            "Message us now for prices and route information.",
        ),
    )

    # No admin images: template falls back to its static files.
    page.hero_video_file = None
    page.hero_video_embed_url = ""
    page.hero_image = None
    page.about_image = None
    page.cta_background = None
    page.hero_button1_link = "#services"
    page.about_button_link = ""
    page.routes_button_link = ""
    page.products_button_link = ""

    page.stats = _rel([
        SimpleNamespace(number=10, **vars(_bi(label=("کشور مسیر", "Route Countries")))),
        SimpleNamespace(number=500, **vars(_bi(label=("محموله موفق", "Successful Shipments")))),
        SimpleNamespace(number=24, **vars(_bi(label=("ساعت پشتیبانی", "Hours Support")))),
    ])

    page.services = _rel([
        _bi(
            title=("حمل‌ونقل زمینی", "Land Transport"),
            description=(
                "انتقال بار با موتر به تمام ولایت‌های افغانستان و کشورهای همسایه.",
                "Truck transport to all provinces of Afghanistan and neighboring countries.",
            ),
        ),
        _bi(
            title=("ترانزیت بین‌المللی", "International Transit"),
            description=(
                "ترانزیت کالا از مرزها و بنادر با اسناد کامل و پیگیری در هر مرحله.",
                "Transit of goods through borders and ports with complete documents and tracking at every step.",
            ),
        ),
        _bi(
            title=("واردات و صادرات", "Import & Export"),
            description=(
                "همکاری در خرید، انتقال و ترخیص کالاهای تجارتی از چین، ایران، روسیه و آسیای میانه.",
                "Support in purchasing, shipping and clearing commercial goods from China, Iran, Russia and Central Asia.",
            ),
        ),
        _bi(
            title=("مشاوره تجارتی", "Trade Consulting"),
            description=(
                "راهنمایی در مورد قیمت‌ها، مسیرها و اسناد مورد نیاز تجارت.",
                "Guidance on prices, routes and the documents your trade needs.",
            ),
        ),
    ])
    for service in page.services.all():
        service.link_page = None

    page.route_stops = _rel([
        _bi(country_name=("افغانستان", "Afghanistan")),
        _bi(country_name=("تاجکستان", "Tajikistan")),
        _bi(country_name=("قرغزستان", "Kyrgyzstan")),
        _bi(country_name=("قزاقستان", "Kazakhstan")),
        _bi(country_name=("روسیه", "Russia")),
        _bi(country_name=("ازبکستان", "Uzbekistan")),
        _bi(country_name=("چین", "China")),
    ])
    for stop in page.route_stops.all():
        stop.flag_image = None

    page.route_notes = _rel([
        _bi(text=(
            "افغانستان – تاجکستان – قرغزستان – قزاقستان – روسیه – ازبکستان – چین",
            "Afghanistan – Tajikistan – Kyrgyzstan – Kazakhstan – Russia – Uzbekistan – China",
        )),
    ])

    page.why_choose_items = _rel([
        _bi(
            title=("قیمت مناسب", "Fair Prices"),
            description=("قیمت شفاف و بدون هزینه پنهان.", "Transparent pricing with no hidden costs."),
        ),
        _bi(
            title=("انتقال امن", "Safe Delivery"),
            description=("بار شما با دقت و مسئولیت به مقصد می‌رسد.", "Your cargo arrives carefully and responsibly."),
        ),
        _bi(
            title=("پیگیری لحظه‌ای", "Live Updates"),
            description=("در هر مرحله از وضعیت بارت خبر می‌شوی.", "You are updated at every stage of the journey."),
        ),
        _bi(
            title=("اسناد کامل", "Complete Documents"),
            description=("تمام اسناد ترانزیت و گمرکی را آماده می‌کنیم.", "We prepare all transit and customs documents."),
        ),
    ])
    for item in page.why_choose_items.all():
        item.icon = None

    page.product_categories = _rel([
        _bi(title=("مواد ساختمانی", "Construction Materials")),
        _bi(title=("ماشین‌آلات", "Machinery")),
        _bi(title=("مواد غذایی", "Food Products")),
        _bi(title=("منسوجات", "Textiles")),
        _bi(title=("وسایل برقی", "Electronics")),
        
    ])
    for product in page.product_categories.all():
        product.image = None

    page.media_gallery = _rel([])
    page.testimonials = _rel([])
    return page

class HomePageView(TemplateView):
    template_name = "home/home_page.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["page"] = _page()
        return context

urlpatterns = [
    # Homepage: existing home_page.html, data supplied above,
    # no Wagtail page tree and no database needed.
    path("", HomePageView.as_view(), name="home"),

    path("django-admin/", admin.site.urls),
    path("admin/", include(wagtailadmin_urls)),
    path("documents/", include(wagtaildocs_urls)),

    # app-level urls: language switch + contact form POST handling.
    path("", include("home.urls")),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    from django.views import defaults as default_views

    urlpatterns += [
        path(
            "400/",
            default_views.bad_request,
            kwargs={"exception": Exception("Bad Request!")},
        ),
        path(
            "403/",
            default_views.permission_denied,
            kwargs={"exception": Exception("Permission Denied")},
        ),
        path(
            "404/",
            default_views.page_not_found,
            kwargs={"exception": Exception("Page not Found")},
        ),
        path("500/", default_views.server_error),
    ]

# Wagtail catch-all stays last for any old Wagtail pages.
urlpatterns += [
    path("", include(wagtail_urls)),
]
