/**
 * Global UI Controller
 */

const UI = {
    highlight(text, query) {
        if (!query) return text;
        const regex = new RegExp(`(${query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')})`, 'gi');
        return text.replace(regex, '<mark class="highlight">$1</mark>');
    },

    async copy(text, btn) {
        try {
            await navigator.clipboard.writeText(text);
            const original = btn.innerHTML;
            btn.innerHTML = '✅ Copied';
            setTimeout(() => btn.innerHTML = original, 2000);
        } catch (err) {
            console.error('Failed to copy:', err);
        }
    },

    initBackToTop() {
        const btn = document.createElement('button');
        btn.className = 'back-to-top';
        btn.innerHTML = '↑';
        document.body.appendChild(btn);

        window.onscroll = () => {
            if (document.body.scrollTop > 400 || document.documentElement.scrollTop > 400) {
                btn.classList.add('visible');
            } else {
                btn.classList.remove('visible');
            }
        };

        btn.onclick = () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        };
    },

    initBreadcrumbs() {
        const breadcrumb = document.querySelector('.breadcrumb');
        if (breadcrumb) {
            const text = breadcrumb.innerText;
            const parts = text.split(' / ');
            breadcrumb.innerHTML = parts.map((p, i) => {
                if (i === 0) return `<a href="index.html">${p}</a>`;
                return p;
            }).join(' / ');
        }
    },

    initTheme() {
        const theme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-theme', theme);

        const nav = document.querySelector('.navbar');
        if (!nav) return;

        const toggle = document.createElement('button');
        toggle.className = 'nav-item theme-toggle-btn';
        toggle.style.marginTop = '20px';
        toggle.style.cursor = 'pointer';
        toggle.style.width = '100%';
        toggle.style.justifyContent = 'flex-start';
        toggle.style.background = 'none';
        toggle.style.border = 'none';
        toggle.innerHTML = `
            <span class="theme-icon">${theme === 'light' ? '🌙' : '☀️'}</span>
            <span>${theme === 'light' ? 'Dark Mode' : 'Light Mode'}</span>
        `;

        toggle.onclick = () => {
            const current = document.documentElement.getAttribute('data-theme');
            const next = current === 'light' ? 'dark' : 'light';
            document.documentElement.setAttribute('data-theme', next);
            localStorage.setItem('theme', next);
            toggle.innerHTML = `
                <span class="theme-icon">${next === 'light' ? '🌙' : '☀️'}</span>
                <span>${next === 'light' ? 'Dark Mode' : 'Light Mode'}</span>
            `;
        };

        nav.appendChild(toggle);
    }
};

window.addEventListener('DOMContentLoaded', () => {
    UI.initBackToTop();
    UI.initBreadcrumbs();
    UI.initTheme();
});
