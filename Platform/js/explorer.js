/**
 * Explorer Controller
 */

const explorerState = {
    query: '',
    domain: 'all',
    category: 'none' // Default to none for zero initial load
};

async function initExplorer() {
    console.log("Initializing Explorer...");
    const container = document.getElementById('explorer-content');

    try {
        const domains = await API.getDomains();
        if (!domains || domains.length === 0) {
            container.innerHTML = `<div class="error">Failed to load ecosystem domains.</div>`;
            return;
        }

        populateDomainFilter(domains);
        await setupExplorerControls(domains);
        await renderExplorer();
        console.log("Explorer initialized.");
    } catch (err) {
        console.error("Critical Explorer Error:", err);
        console.trace(); // Show exactly where it happened
        container.innerHTML = `<div class="error">An unexpected error occurred while mapping the ecosystem. Check console for details.</div>`;
    }
}

async function populateDomainFilter(domains) {
    const filter = document.getElementById('domainFilter');
    filter.innerHTML = `<option value="all">All Domains</option>`;

    domains.forEach(domain => {
        const opt = document.createElement('option');
        opt.value = domain.slug || domain.id;
        opt.innerText = `${domain.name} (${domain.topiccount || 0})`;
        filter.appendChild(opt);
    });
}

async function setupExplorerControls(allDomains) {
    const domainFilter = document.getElementById('domainFilter');
    const searchInput = document.getElementById('topicSearch');
    const categoryFilters = document.getElementById('categoryFilters');
    
    const categoryMap = categorizeDomains(allDomains);

    const url = new URL(window.location.href);
    let initialDomain = url.searchParams.get('domain') || 'all';
    let initialCategory = url.searchParams.get('track'); // No default to 'all'
    const initialQuery = url.searchParams.get('q') || '';

    const domainValues = new Set(['all', ...allDomains.map(domain => domain.slug || domain.id)]);
    const categoryValues = new Set(['all', ...Object.keys(categoryMap)]);

    // If 'track' is provided but is actually a domain slug, treat it as the domain
    if (initialCategory && initialDomain === 'all' && domainValues.has(initialCategory)) {
        initialDomain = initialCategory;
        initialCategory = 'all';
    }

    explorerState.domain = domainValues.has(initialDomain) ? initialDomain : 'all';
    explorerState.category = (initialCategory && categoryValues.has(initialCategory)) ? initialCategory : 'none';
    explorerState.query = initialQuery;

    // Consistency check
    if (explorerState.domain !== 'all' && explorerState.category !== 'all') {
        const domainsInCategory = categoryMap[explorerState.category] || [];
        const isInTrack = domainsInCategory.some(d => (d.slug || d.id) === explorerState.domain);
        if (!isInTrack) {
            explorerState.category = 'all';
        }
    }

    domainFilter.value = explorerState.domain;
    searchInput.value = explorerState.query;

    await renderCategoryFilters(categoryFilters, categoryMap);

    domainFilter.addEventListener('change', async event => {
        explorerState.domain = event.target.value;
        
        // If a specific domain is selected, ensure it's compatible with the current category
        if (explorerState.domain !== 'all' && explorerState.category !== 'all') {
            const domainsInCategory = categoryMap[explorerState.category] || [];
            const isInTrack = domainsInCategory.some(d => (d.slug || d.id) === explorerState.domain);
            
            if (!isInTrack) {
                explorerState.category = 'all';
                await renderCategoryFilters(categoryFilters, categoryMap);
            }
        }

        syncExplorerUrl();
        await renderExplorer();
    });

    let searchTimeout;
    searchInput.addEventListener('input', event => {
        clearTimeout(searchTimeout);
        searchTimeout = setTimeout(async () => {
            explorerState.query = event.target.value.toLowerCase();
            syncExplorerUrl();
            await renderExplorer();
        }, 300);
    });
}

function categorizeDomains(domains) {
    const categories = {
        'Frontend': ['frontend', 'web', 'css', 'html', 'browser'],
        'Backend': ['backend', 'server', 'node', 'express', 'runtime'],
        'Databases': ['database', 'db', 'postgres', 'mysql', 'sql', 'nosql'],
        'DevOps & Infra': ['devops', 'docker', 'kubernetes', 'ci', 'terraform', 'infrastructure'],
        'Cloud': ['cloud', 'aws', 'gcp', 'azure'],
        'Security': ['security', 'auth', 'encryption'],
        'AI / ML': ['ai', 'ml', 'machine-learning', 'data-science'],
        'Testing & QA': ['testing', 'qa', 'tdd'],
        'Systems & Networking': ['os', 'network', 'system', 'distributed'],
        'Design & Arch': ['design', 'architecture', 'system-design'],
        'Leadership': ['leadership', 'career', 'management']
    };

    const mapping = {};
    Object.keys(categories).forEach(key => {
        mapping[key] = [];
    });
    mapping.Other = [];

    domains.forEach(domain => {
        const key = `${domain.slug || ''} ${domain.id || ''} ${domain.name || ''}`.toLowerCase();
        let placed = false;

        for (const [category, keywords] of Object.entries(categories)) {
            if (keywords.some(keyword => key.includes(keyword))) {
                mapping[category].push(domain);
                placed = true;
                break;
            }
        }

        if (!placed) {
            mapping.Other.push(domain);
        }
    });

    return Object.fromEntries(
        Object.entries(mapping).filter(([, domainsInCategory]) => domainsInCategory.length > 0)
    );
}

async function renderCategoryFilters(container, categoryMap) {
    container.innerHTML = '';
    const stats = await API.getStats();

    const filters = [{
        key: 'all',
        label: 'All Tracks',
        count: stats.topics
    }];

    Object.entries(categoryMap).forEach(([label, domains]) => {
        filters.push({
            key: label,
            label,
            count: domains.reduce((total, d) => total + (d.topiccount || 0), 0)
        });
    });

    filters.forEach(filter => {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = `filter-chip${explorerState.category === filter.key ? ' active' : ''}`;
        btn.dataset.category = filter.key;
        btn.innerHTML = `<span>${filter.label}</span><strong>${filter.count}</strong>`;
        btn.addEventListener('click', async () => {
            explorerState.category = filter.key;
            explorerState.domain = 'all';
            document.getElementById('domainFilter').value = 'all';

            syncExplorerUrl();
            await renderCategoryFilters(container, categoryMap);
            await renderExplorer();
        });
        container.appendChild(btn);
    });
}

async function renderExplorer() {
    const container = document.getElementById('explorer-content');
    
    // If no category and no search, show prompt to select a track
    if (explorerState.category === 'none' && !explorerState.query && explorerState.domain === 'all') {
        container.innerHTML = `
            <div class="empty-state">
                <div style="font-size: 3.5rem; margin-bottom: 24px;">🗺️</div>
                <h3 style="font-size: 1.5rem; margin-bottom: 12px;">Welcome to the TechLead Roadmap</h3>
                <p style="color: var(--text-muted); max-width: 480px; margin: 0 auto;">
                    Select a <strong>Focus Track</strong> above or use the <strong>Search</strong> to start exploring 5,000+ technical engineering nodes.
                </p>
            </div>
        `;
        const summary = document.getElementById('resultsSummary');
        if (summary) summary.innerHTML = 'Select a track to start';
        return;
    }

    // Initial Skeleton State
    container.innerHTML = `
        <div class="topics-grid">
            ${Array(8).fill(0).map(() => '<div class="skeleton" style="height: 320px; border-radius: 16px;"></div>').join('')}
        </div>
    `;

    syncExplorerUrl();

    // PERFORMANCE OPTIMIZATION:
    // We first fetch domains to know which ones belong to the current category.
    // Then we only fetch topics for those specific domains.
    const allDomains = await API.getDomains();
    const domains = getFilteredDomains(allDomains);
    const domainIds = domains.map(d => d.id);

    // Fetch only relevant topics
    const topics = await API.getTopics(
        explorerState.domain, 
        explorerState.query, 
        explorerState.domain === 'all' ? domainIds : []
    );

    container.innerHTML = '';
    if (domains.length === 0 || topics.length === 0) {
        container.innerHTML = `
            <div class="empty-state card" style="text-align: center; padding: 60px;">
                <h3 style="font-size: 1.5rem; margin-bottom: 12px;">No topics matched this filter</h3>
                <p style="color: var(--text-muted); margin-bottom: 24px;">Try a different keyword or explore our featured domains below.</p>
                <button class="btn btn-primary" onclick="resetAllFilters()">Reset All Filters</button>
            </div>
        `;
        updateResultsSummary(document.getElementById('resultsSummary'), 0, 0);
        return;
    }

    let totalDisplayedTopics = 0;
    domains.forEach(domain => {
        // Use lowercase keys matching the API response
        const domainTopics = topics.filter(t => t.domainid === domain.id);
        if (domainTopics.length > 0) {
            const section = renderDomainSection(domain, domainTopics, allDomains);
            container.appendChild(section);
            totalDisplayedTopics += domainTopics.length;
        }
    });

    updateResultsSummary(document.getElementById('resultsSummary'), domains.length, totalDisplayedTopics);
    
    // Bind collapse events to new domain sections
    addDomainCollapseHandlers();
}

function resetAllFilters() {
    explorerState.query = '';
    explorerState.domain = 'all';
    explorerState.category = 'all';
    
    document.getElementById('topicSearch').value = '';
    document.getElementById('domainFilter').value = 'all';
    
    syncExplorerUrl();
    renderExplorer();
}

function getFilteredDomains(domains) {
    const categoryMap = categorizeDomains(domains);
    const selectedCategoryDomains = explorerState.category === 'all'
        ? domains
        : (categoryMap[explorerState.category] || []);

    return selectedCategoryDomains.filter(domain => {
        const slug = domain.slug || domain.id;
        return explorerState.domain === 'all' || slug === explorerState.domain;
    });
}

function topicMatchesQuery(topic, query) {
    if (!query) return true;

    const haystack = [
        topic.name,
        topic.short_description,
        topic.long_description,
        topic.category,
        ...(topic.tags || [])
    ].join(' ').toLowerCase();

    return haystack.includes(query);
}

function updateResultsSummary(summary, domainCount, topicCount) {
    const parts = [];

    parts.push(`${topicCount.toLocaleString()} topics`);
    parts.push(`${domainCount} domain${domainCount === 1 ? '' : 's'}`);

    if (explorerState.category !== 'all') {
        parts.push(explorerState.category);
    }

    if (explorerState.query) {
        parts.push(`matching "${explorerState.query}"`);
    }

    summary.innerText = parts.join(' • ');
}

function syncExplorerUrl() {
    const url = new URL(window.location.href);

    if (explorerState.domain !== 'all') {
        url.searchParams.set('domain', explorerState.domain);
    } else {
        url.searchParams.delete('domain');
    }

    if (explorerState.category !== 'all') {
        url.searchParams.set('track', explorerState.category);
    } else {
        url.searchParams.delete('track');
    }

    if (explorerState.query) {
        url.searchParams.set('q', explorerState.query);
    } else {
        url.searchParams.delete('q');
    }

    window.history.replaceState({}, '', url);
}

function renderDomainSection(domain, topics, allDomains) {
    const section = document.createElement('section');
    section.className = 'domain-section';
    section.id = domain.id;
    section.dataset.domainSlug = domain.slug || domain.id;

    const visibleTopics = explorerState.query ? topics : topics.slice(0, 8);
    const hiddenTopics = explorerState.query ? [] : topics.slice(8);
    const track = getDomainTrackLabel(domain, allDomains);

    section.innerHTML = `
        <div class="domain-header">
            <div>
                <div class="domain-kicker">${track}</div>
                <h2>${domain.name} <span class="badge badge-indigo">${topics.length}</span></h2>
                <p class="domain-description">${domain.description || 'Explore the core concepts, practical tooling, and advanced topics inside this domain.'}</p>
            </div>
            <button class="collapse-btn" aria-expanded="true">Collapse</button>
        </div>
        <div class="topics-grid"></div>
    `;

    const grid = section.querySelector('.topics-grid');
    visibleTopics.forEach(topic => {
        grid.appendChild(createTopicCard(topic));
    });

    if (hiddenTopics.length > 0) {
        const btn = document.createElement('button');
        btn.className = 'load-all-btn';
        btn.innerText = `Show ${hiddenTopics.length} more topics`;
        btn.onclick = () => {
            btn.remove();
            hiddenTopics.forEach(topic => grid.appendChild(createTopicCard(topic)));
        };
        section.appendChild(btn);
    }

    return section;
}

function getDomainTrackLabel(domain, domains) {
    const categoryMap = categorizeDomains(domains);

    for (const [label, entries] of Object.entries(categoryMap)) {
        if (entries.some(entry => entry.id === domain.id)) {
            return label;
        }
    }

    return 'General';
}

function addDomainCollapseHandlers() {
    const sections = Array.from(document.querySelectorAll('.domain-section'));
    sections.forEach(section => {
        const btn = section.querySelector('.collapse-btn');
        if (!btn || btn.dataset.bound === 'true') return;

        btn.dataset.bound = 'true';
        btn.addEventListener('click', () => {
            const expanded = btn.getAttribute('aria-expanded') === 'true';
            section.classList.toggle('collapsed', expanded);
            btn.innerText = expanded ? 'Expand' : 'Collapse';
            btn.setAttribute('aria-expanded', expanded ? 'false' : 'true');
        });
    });
}

function createTopicCard(topic) {
    const card = document.createElement('div');
    card.className = `topic-card card${topic.completed ? ' completed' : ''}`;
    const q = explorerState.query;
    
    card.innerHTML = `
        <div class="topic-card-head">
            <div style="display: flex; align-items: center; gap: 10px;">
                <button class="complete-btn ${topic.completed ? 'active' : ''}" title="Mark as Completed">
                    <svg width="20" height="20" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7"></path></svg>
                </button>
                <h4>${UI.highlight(topic.name, q)}</h4>
            </div>
            <span class="badge badge-sky">${topic.category || 'Core'}</span>
        </div>
        <p class="topic-description">${UI.highlight(topic.short_description || topic.long_description, q)}</p>
        
        <div class="topic-expanded-content" style="display: none; margin-top: 16px; border-top: 1px solid var(--border); padding-top: 16px;">
            <div class="topic-detail-section">
                <strong>Internal Working</strong>
                <p>${UI.highlight(topic.internal_working || 'Detailed internal logic not provided.', q)}</p>
            </div>
            
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-top: 16px;">
                <div>
                    <strong style="color: var(--success); font-size: 0.8rem;">Tradeoffs</strong>
                    <ul style="font-size: 0.75rem; padding-left: 16px; color: var(--text-muted);">
                        ${(topic.tradeoffs || []).map(t => `<li>${t}</li>`).join('')}
                    </ul>
                </div>
                <div>
                    <strong style="color: var(--error); font-size: 0.8rem;">Failure Modes</strong>
                    <ul style="font-size: 0.75rem; padding-left: 16px; color: var(--text-muted);">
                        ${(topic.failure_modes || []).map(f => `<li>${f}</li>`).join('')}
                    </ul>
                </div>
            </div>

            <div class="topic-related" style="margin-top: 16px;">
                <strong style="font-size: 0.8rem;">Related Nodes</strong>
                <div style="display: flex; flex-wrap: wrap; gap: 4px; margin-top: 4px;">
                    ${(topic.related_topic_ids || []).map(id => `<span class="badge" style="font-size: 0.6rem; background: var(--bg-surface); border: 1px solid var(--border);">${id}</span>`).join('')}
                </div>
            </div>
        </div>

        <div class="card-footer" style="margin-top: 12px; display: flex; justify-content: space-between; align-items: center;">
            <span style="font-size: 0.75rem; color: var(--text-muted);">Order: ${topic.learning_order || 0}</span>
            <button class="btn btn-outline btn-sm expand-topic" style="padding: 4px 8px; font-size: 0.7rem;">Details ↓</button>
        </div>
    `;

    card.querySelector('.complete-btn').onclick = async (e) => {
        e.stopPropagation();
        const res = await API.toggleProgress('topic', topic.id);
        if (res) {
            card.classList.toggle('completed');
            e.currentTarget.classList.toggle('active');
        }
    };

    card.querySelector('.expand-topic').onclick = (e) => {
        e.stopPropagation();
        const content = card.querySelector('.topic-expanded-content');
        const isHidden = content.style.display === 'none';
        content.style.display = isHidden ? 'block' : 'none';
        e.target.innerText = isHidden ? 'Hide ↑' : 'Details ↓';
    };

    return card;
}


window.addEventListener('DOMContentLoaded', initExplorer);
