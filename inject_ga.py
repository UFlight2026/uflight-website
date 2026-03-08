import os

GA_SNIPPET = (
    '  <!-- Google Analytics (GA4) -->\n'
    '  <script async src="https://www.googletagmanager.com/gtag/js?id=G-70ZMZ7CMBR"></script>\n'
    '  <script>\n'
    '    window.dataLayer = window.dataLayer || [];\n'
    '    function gtag(){dataLayer.push(arguments);}\n'
    '    gtag("js", new Date());\n'
    '    gtag("config", "G-70ZMZ7CMBR");\n'
    '  </script>\n'
    '  <script src="js/analytics.js" defer></script>\n'
    '</head>'
)

pages = [
    'index.html', 'about.html', 'hums.html', 'ai-maintenance.html',
    'platforms.html', 'research.html', 'resources.html', 'contact.html'
]

for p in pages:
    with open(p, 'r') as f:
        content = f.read()
    if 'G-70ZMZ7CMBR' not in content:
        content = content.replace('</head>', GA_SNIPPET, 1)
        with open(p, 'w') as f:
            f.write(content)
        print('Updated: ' + p)
    else:
        print('Already has GA: ' + p)
