/**
 * Dashboard Controller
 */

async function initDashboard() {
    const [stats, domains] = await Promise.all([
        API.getStats(),
        API.getDomains()
    ]);

    // Update Stats
    document.getElementById('total-topics').innerText = stats.topics.toLocaleString();
    document.getElementById('total-rels').innerText = stats.rels.toLocaleString();
    document.getElementById('total-domains').innerText = stats.domains;

    // Render Featured Domains
    const container = document.getElementById('featured-domains');
    if (container) {
        domains.slice(0, 6).forEach(domain => {
            const card = document.createElement('div');
            card.className = 'domain-card';
            card.innerHTML = `
                <h4>${domain.name}</h4>
                <p>${domain.description}</p>
                <a href="explorer.html?track=${domain.slug}" style="font-size: 0.8rem; color: var(--primary); font-weight: 600;">Explore Domain →</a>
            `;
            container.appendChild(card);
        });
    }
}

document.addEventListener('DOMContentLoaded', initDashboard);
