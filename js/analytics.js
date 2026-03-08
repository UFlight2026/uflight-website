/* ===========================
   UFlight™ — Google Analytics
   Event Tracking (GA4: G-70ZMZ7CMBR)
   =========================== */

(function () {
    'use strict';

    // ── Detect current page ──────────────────────────────
    const page = (function () {
        const p = window.location.pathname.split('/').pop() || 'index.html';
        const map = {
            'index.html': 'home',
            '': 'home',
            'about.html': 'about',
            'hums.html': 'hums_systems',
            'ai-maintenance.html': 'ai_predictive_maintenance',
            'platforms.html': 'platforms',
            'research.html': 'research',
            'resources.html': 'resources',
            'contact.html': 'contact'
        };
        return map[p] || p.replace('.html', '');
    })();

    // ── Helper: fire GA4 event ───────────────────────────
    function track(eventName, params) {
        if (typeof gtag !== 'function') return;
        gtag('event', eventName, Object.assign({ page_section: page }, params));
    }

    // ── Page-view event with page label ─────────────────
    window.addEventListener('load', function () {
        track('page_view_custom', {
            page_label: page,
            page_title: document.title
        });
    });

    // ── CTA Button clicks ────────────────────────────────
    document.querySelectorAll('.btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            track('cta_click', {
                button_text: btn.textContent.trim(),
                button_href: btn.getAttribute('href') || '',
                page_section: page
            });
        });
    });

    // ── Nav link clicks ──────────────────────────────────
    document.querySelectorAll('.nav-links a').forEach(function (a) {
        a.addEventListener('click', function () {
            track('nav_click', {
                nav_item: a.textContent.trim(),
                nav_href: a.getAttribute('href') || ''
            });
        });
    });

    // ── "Learn More" card clicks ─────────────────────────
    document.querySelectorAll('.card a, .hums-body a, .platforms a').forEach(function (a) {
        a.addEventListener('click', function () {
            const card = a.closest('.card, .hums-section, .platform-card');
            const cardTitle = card ? (card.querySelector('h3') || card.querySelector('h2') || {}).textContent : '';
            track('card_learn_more_click', {
                card_title: (cardTitle || '').trim(),
                link_href: a.getAttribute('href') || ''
            });
        });
    });

    // ── Resource download clicks ─────────────────────────
    document.querySelectorAll('.resource-item').forEach(function (item) {
        item.addEventListener('click', function () {
            const title = (item.querySelector('.resource-title') || {}).textContent || '';
            track('resource_download_click', {
                resource_name: title.trim()
            });
        });
    });

    // ── Contact form submission ──────────────────────────
    const form = document.getElementById('contact-form');
    if (form) {
        form.addEventListener('submit', function () {
            const org = (form.querySelector('#organization') || {}).value || '';
            const platform = (form.querySelector('#platform') || {}).value || '';
            track('contact_form_submit', {
                organization: org,
                platform_interest: platform
            });
        });
    }

    // ── Scroll depth milestones ──────────────────────────
    const milestones = { 25: false, 50: false, 75: false, 90: false };
    window.addEventListener('scroll', function () {
        const scrolled = Math.round(
            (window.scrollY / (document.body.scrollHeight - window.innerHeight)) * 100
        );
        [25, 50, 75, 90].forEach(function (m) {
            if (!milestones[m] && scrolled >= m) {
                milestones[m] = true;
                track('scroll_depth', { depth_percent: m });
            }
        });
    }, { passive: true });

    // ── Pipeline step hover (HUMS architecture) ──────────
    document.querySelectorAll('.pipeline-step').forEach(function (step) {
        step.addEventListener('mouseenter', function () {
            const label = (step.querySelector('h4') || {}).textContent || '';
            track('pipeline_step_hover', { step_label: label.trim() });
        });
    });

    // ── Social icon clicks ───────────────────────────────
    document.querySelectorAll('.social-btn').forEach(function (btn) {
        btn.addEventListener('click', function () {
            track('social_icon_click', {
                platform: btn.getAttribute('title') || btn.textContent.trim()
            });
        });
    });

})();
