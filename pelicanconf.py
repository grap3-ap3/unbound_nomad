AUTHOR = 'The Unbound Nomad'
SITENAME = 'The Unbound Nomad'
SITEURL = 'https://www.unboundnomad.com'
PATH = 'content'
OUTPUT_PATH = 'output'
PLUGIN_PATHS = ['plugins']
PLUGINS = ['img_attrs']
STATIC_PATHS = ['images', 'extra']

EXTRA_PATH_METADATA = {
    'extra/custom.css': {'path': 'static/custom.css'},
}
# Everything in content/extra/root is copied to the site root as-is:
# CNAME (keeps the custom domain on GitHub Pages), robots.txt, favicon set, web manifest.
import os
_ROOT_EXTRAS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content', 'extra', 'root')
for _f in os.listdir(_ROOT_EXTRAS):
    EXTRA_PATH_METADATA['extra/root/' + _f] = {'path': _f}

# Flex supports loading a custom CSS file via CUSTOM_CSS
CUSTOM_CSS = 'static/custom.css'  # :contentReference[oaicite:1]{index=1}

# --- Template overrides (so we can replace only the footer without forking Flex) ---
THEME_TEMPLATES_OVERRIDES = ['theme_overrides/templates']  # :contentReference[oaicite:2]{index=2}

# --- Choose footer style: "biker" or "premium" ---
FOOTER_STYLE = 'biker'
FOOTER_TAGLINE = "All-inclusive motorcycle adventures. You show up. We handle the rest."
FOOTER_CTA_TEXT = "Book a Ride"
FOOTER_CTA_URL = "/pages/contact.html"   # change if your contact URL differs

DELETE_OUTPUT_DIRECTORY = True

TIMEZONE = 'UTC'

DEFAULT_LANG = 'en'
#THEME = '..\\Flex'
THEME = 'D:\\Dropbox\\projects\\code\\github\\pelican-themes\\Flex'
SITELOGO = '/images/logo-web.jpg'
FAVICON = 'favicon.png'

# --- SEO / sharing ---
# Pages and articles can override these with `Meta_title:`, `Description:` and `Og_image:` metadata.
SITE_META_TITLE = 'The Unbound Nomad | Motorcycle Rides & Trip Planning'
SITEDESCRIPTION = ("Motorcycle rides, concierge trip planning, and rider resources from "
                   "The Unbound Nomad. You show up. We handle the rest.")
OG_DEFAULT_IMAGE = 'images/og-default.jpg'
REL_CANONICAL = True
ROBOTS = 'index, follow'

# sitemap.xml is rendered from theme_overrides/templates/sitemap.html
DIRECT_TEMPLATES = ['index', 'tags', 'categories', 'authors', 'archives', 'sitemap']
SITEMAP_SAVE_AS = 'sitemap.xml'
# Feed generation is usually not desired when developing
#FEED_ALL_ATOM = None
#CATEGORY_FEED_ATOM = None
#TRANSLATION_FEED_ATOM = None
#AUTHOR_FEED_ATOM = None
#AUTHOR_FEED_RSS = None

############
# Added 1/24
ARTICLE_PATHS = ['articles']
articles_page = 'articles_page'
ARTICLE_URL = 'blog/{slug}.html'
ARTICLE_SAVE_AS = 'blog/{slug}.html'
ARTICLE_ORDER_BY = 'reversed-date'
PAGE_PATHS = ['pages']
PAGE_URL = 'pages/{slug}.html'
PAGE_SAVE_AS = 'pages/{slug}.html'
# Sidebar menu order: each published page has an `Order:` line (01, 02, ...).
# Every published page needs one, or the sort in partial/sidebar.html breaks.
PAGES_SORT_ATTRIBUTE = 'order'
# Drafts (Status: draft) are not written to the site at all, so they can't be viewed by URL
DRAFT_SAVE_AS = ''
DRAFT_PAGE_SAVE_AS = ''
#DIRECT_TEMPLATES = ['index']
#PAGINATED_TEMPLATES = ['index']
#TEMPLATE_PAGES = {'index': 'blog/index.html'}
# END ADD
############
# Blogroll
#LINKS = (
#    ("Indian Motorcycles", "https://www.indianmotorcycle.com"),
#    ("Lexin Moto", "https://lexin-moto.com"),
#    ("Shoei Helmets", "https://shoei-helmets.com/"),
#)

# Social widget
SOCIAL = (('facebook', 'https://www.facebook.com/theunboundnomad'),
          ('instagram', 'https://www.instagram.com/unbound_nomad/'),
          ('tiktok', 'https://www.tiktok.com/@unbound_nomad'),
          ('youtube', 'https://www.youtube.com/channel/UCSwqxCzCY1_h9rxFOdAtbBg'),)


DEFAULT_PAGINATION = 5

# Uncomment following line if you want document-relative URLs when developing
RELATIVE_URLS = True

# --- Email signup box placement ---
def insert_mid(html, box, at=0.3):
    """Insert box before the top-level h2/h3 (else after the paragraph) nearest `at` of the way down."""
    import re
    stack, heads, paras = [], [], []  # stack: True for a box the signup must not go inside
    for m in re.finditer(r'<(/?)(div|ul|ol|table|blockquote|section|figure|h2|h3|p)\b[^>]*>', html):
        close, tag = m.group(1), m.group(2)
        if tag in ('h2', 'h3'):
            if not close and not any(stack):
                heads.append(m.start())
        elif tag == 'p':
            if close and not any(stack):
                paras.append(m.end())
        elif close:
            if stack:  # posts may have stray closers
                stack.pop()
        else:
            stack.append(tag != 'div' or 'style=' in m.group(0) or 'class=' in m.group(0))
    low, high = 0.1 * len(html), 0.6 * len(html)
    spots = [i for i in heads if low <= i <= high] or [i for i in paras if low <= i <= high]
    # short post under a tall hero block: first spot after it
    spots = spots or [i for i in paras + heads if low <= i < 0.9 * len(html)]
    if not spots:
        return html + box
    i = min(spots, key=lambda i: abs(i - at * len(html)))
    return html[:i] + box + html[i:]

JINJA_FILTERS = {'insert_mid': insert_mid}

# --- Email signup box wording ---
# Fill these in to change the heading/intro on every signup box the templates add
# (posts, home, gear, about, micro-adventures, Windy 9 guide). Empty = the standard wording.
SIGNUP_HEADING = 'Get the free Windy 9 Ride-Day Planner'
SIGNUP_INTRO = 'Sign up, confirm by email, and your welcome email brings the planner. Then about twice a month: route guides, gear notes and trip dates. Unsubscribe any time.'

DISPLAY_CATEGORIES_ON_MENU = False
DISPLAY_PAGES_ON_MENU = True
MAIN_MENU = False

from datetime import date
CURRENT_YEAR = str(date.today().year)
