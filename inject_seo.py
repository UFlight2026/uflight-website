import os

BASE_URL = 'https://uflight.in'
SITE_NAME = 'UFlight™'
OG_IMAGE = 'https://images.unsplash.com/photo-1473968512647-3e447244af8f?w=1200&q=80'
TWITTER_HANDLE = '@UFlight_in'

pages = {
    'index.html': {
        'url': BASE_URL + '/',
        'title': 'UFlight™ — Smart Health Monitoring for Autonomous Flight',
        'description': 'UFlight™ develops next-generation Health and Usage Monitoring Systems (HUMS) powered by AI, machine learning, and real-time analytics for aerospace and autonomous platforms.',
        'keywords': 'HUMS, health monitoring, predictive maintenance, aerospace, autonomous vehicles, drones, AI, machine learning, UFlight',
        'image': OG_IMAGE,
        'type': 'website',
    },
    'about.html': {
        'url': BASE_URL + '/about.html',
        'title': 'About UFlight™ | Aerospace Health Monitoring Technology',
        'description': 'Learn about UFlight™ — a technology platform advancing HUMS for aerospace and autonomous vehicles through AI, machine learning, and advanced sensor technology.',
        'keywords': 'about UFlight, aerospace technology, HUMS research, autonomous vehicles, health monitoring systems',
        'image': 'https://images.unsplash.com/photo-1581091226825-a6a2a5aee158?w=1200&q=80',
        'type': 'website',
    },
    'hums.html': {
        'url': BASE_URL + '/hums.html',
        'title': 'HUMS Systems | Drone, Aircraft, Helicopter & Maritime — UFlight™',
        'description': 'Comprehensive Health and Usage Monitoring Systems for drones, fixed-wing aircraft, helicopters, and maritime vessels. Real-time analytics and predictive maintenance.',
        'keywords': 'HUMS, drone health monitoring, aircraft HUMS, helicopter HUMS, maritime HUMS, vibration monitoring, predictive maintenance',
        'image': OG_IMAGE,
        'type': 'website',
    },
    'ai-maintenance.html': {
        'url': BASE_URL + '/ai-maintenance.html',
        'title': 'AI Predictive Maintenance | UFlight™',
        'description': 'AI/ML-powered anomaly detection, fault diagnosis, remaining useful life prediction, digital twin simulation, and fleet analytics for aerospace platforms.',
        'keywords': 'AI predictive maintenance, anomaly detection, fault detection, remaining useful life, digital twin, machine learning, aerospace AI',
        'image': 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=1200&q=80',
        'type': 'website',
    },
    'platforms.html': {
        'url': BASE_URL + '/platforms.html',
        'title': 'Monitoring Platforms | UFlight™',
        'description': 'End-to-end HUMS solutions across autonomous drone fleets, commercial aircraft, helicopter operations, and maritime vessels.',
        'keywords': 'drone monitoring platform, aircraft fleet monitoring, helicopter condition monitoring, maritime fleet health, HUMS platforms',
        'image': 'https://images.unsplash.com/photo-1527977966376-1c8408f9f108?w=1200&q=80',
        'type': 'website',
    },
    'research.html': {
        'url': BASE_URL + '/research.html',
        'title': 'Research | Aerospace HUMS & AI Research — UFlight™',
        'description': 'UFlight™ research in health monitoring systems, sensor technologies, flight data analytics, AI for aerospace, and digital twin systems.',
        'keywords': 'aerospace research, HUMS research, sensor technology, flight data analytics, AI aerospace, digital twin, UAV research',
        'image': 'https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200&q=80',
        'type': 'website',
    },
    'resources.html': {
        'url': BASE_URL + '/resources.html',
        'title': 'Resources | Publications & Technical Reports — UFlight™',
        'description': 'Access UFlight™ publications, technical reports, architecture diagrams, and system design documents on HUMS and predictive maintenance.',
        'keywords': 'HUMS publications, technical reports, aerospace papers, architecture diagrams, system design, predictive maintenance documents',
        'image': OG_IMAGE,
        'type': 'website',
    },
    'contact.html': {
        'url': BASE_URL + '/contact.html',
        'title': 'Contact UFlight™ | Aerospace HUMS Technology',
        'description': 'Connect with UFlight™ for technology enquiries, research collaborations, or to explore HUMS platform solutions for your fleet.',
        'keywords': 'contact UFlight, HUMS enquiry, aerospace collaboration, health monitoring partnership',
        'image': OG_IMAGE,
        'type': 'website',
    },
}

SEO_TEMPLATE = '''  <!-- ── Core SEO ─────────────────────────────────── -->
  <meta name="description" content="{description}" />
  <meta name="keywords" content="{keywords}" />
  <meta name="author" content="UFlight™" />
  <meta name="robots" content="index, follow" />
  <link rel="canonical" href="{url}" />

  <!-- ── Open Graph (Facebook, WhatsApp, LinkedIn, Instagram) -->
  <meta property="og:type"        content="{type}" />
  <meta property="og:site_name"   content="{site_name}" />
  <meta property="og:title"       content="{title}" />
  <meta property="og:description" content="{description}" />
  <meta property="og:url"         content="{url}" />
  <meta property="og:image"       content="{image}" />
  <meta property="og:image:width"  content="1200" />
  <meta property="og:image:height" content="630" />
  <meta property="og:image:alt"   content="{site_name} — Aerospace Health Monitoring" />
  <meta property="og:locale"      content="en_IN" />

  <!-- ── Twitter / X Card ──────────────────────────── -->
  <meta name="twitter:card"        content="summary_large_image" />
  <meta name="twitter:site"        content="{twitter}" />
  <meta name="twitter:creator"     content="{twitter}" />
  <meta name="twitter:title"       content="{title}" />
  <meta name="twitter:description" content="{description}" />
  <meta name="twitter:image"       content="{image}" />
  <meta name="twitter:image:alt"   content="{site_name} — Aerospace Health Monitoring" />

  <!-- ── WhatsApp specific ─────────────────────────── -->
  <meta property="og:image:type"   content="image/jpeg" />'''

MARKER = '<!-- Google Analytics'

for filename, data in pages.items():
    with open(filename, 'r') as f:
        content = f.read()

    # Only inject if not already done
    if 'og:title' in content:
        print('Already has OG tags: ' + filename)
        continue

    seo_block = SEO_TEMPLATE.format(
        description=data['description'],
        keywords=data['keywords'],
        url=data['url'],
        type=data['type'],
        site_name=SITE_NAME,
        title=data['title'],
        image=data['image'],
        twitter=TWITTER_HANDLE,
    )

    # Insert before the GA comment (which we already added)
    if MARKER in content:
        content = content.replace('\n  ' + MARKER, '\n' + seo_block + '\n\n  ' + MARKER, 1)
    else:
        content = content.replace('</head>', seo_block + '\n</head>', 1)

    with open(filename, 'w') as f:
        f.write(content)
    print('SEO added: ' + filename)
