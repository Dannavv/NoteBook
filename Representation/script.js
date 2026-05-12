/**
 * Infinite Tech Lead Roadmap - Article Visualizer
 */

let fullData = null;
let currentSearch = '';

async function init() {
    try {
        const response = await fetch('../TechLead/techlead_knowledge_graph.json');
        fullData = await response.json();
        
        updateStats();
        renderSidebar();
        renderInitialContent();
        setupEventListeners();
        
        document.querySelector('.loader-container').style.display = 'none';
    } catch (error) {
        console.error("Failed to load roadmap data:", error);
    }
}

function updateStats() {
    document.getElementById('count-domains').innerText = fullData.meta.total_domains;
    document.getElementById('count-topics').innerText = fullData.meta.total_topics;
    document.getElementById('count-projects').innerText = fullData.projects.length;
}

function renderSidebar() {
    const nav = document.getElementById('domainNav');
    nav.innerHTML = '<p class="nav-label">Core Domains</p>';
    
    // Show top 20 domains in sidebar for brevity
    fullData.domains.slice(0, 20).forEach(domain => {
        const a = document.createElement('a');
        a.href = `#domain-${domain.slug}`;
        a.className = 'domain-link';
        a.innerText = domain.name;
        nav.appendChild(a);
    });
    
    if (fullData.domains.length > 20) {
        const more = document.createElement('p');
        more.className = 'nav-label';
        more.innerText = `+ ${fullData.domains.length - 20} more domains`;
        nav.appendChild(more);
    }
}

function renderInitialContent() {
    const container = document.getElementById('roadmap-container');
    container.innerHTML = '';
    
    // Render all domains to provide the 'all information' view
    fullData.domains.forEach(domain => {
        const section = createDomainSection(domain);
        container.appendChild(section);
    });
}

function createDomainSection(domain) {
    const section = document.createElement('section');
    section.id = `domain-${domain.slug}`;
    
    // Find all topics for this domain
    const allDomainTopics = fullData.topics.filter(t => t.domain_id === domain.id);
    
    const h2 = document.createElement('h2');
    h2.innerHTML = `${domain.name} <span class="badge">${allDomainTopics.length} Topics</span>`;
    section.appendChild(h2);
    
    const p = document.createElement('p');
    p.innerText = domain.description;
    section.appendChild(p);
    
    const topicsGrid = document.createElement('div');
    topicsGrid.className = 'topics-grid';
    
    // Show top 16 topics for the initial view, with a 'Load All' option
    const initialTopics = allDomainTopics.slice(0, 16);
    
    initialTopics.forEach(topic => {
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.innerHTML = `
            <h4>${topic.name}</h4>
            <p>${topic.short_description}</p>
            <div class="card-meta">
                <span>Diff: ${topic.difficulty_score}/10</span> • 
                <span>${topic.estimated_learning_hours}h</span>
            </div>
        `;
        card.onclick = () => showTopicDetails(topic);
        topicsGrid.appendChild(card);
    });
    
    section.appendChild(topicsGrid);
    
    if (allDomainTopics.length > 16) {
        const btn = document.createElement('button');
        btn.className = 'load-more-btn';
        btn.innerText = `View all ${allDomainTopics.length} topics in ${domain.name}`;
        btn.onclick = () => {
            btn.style.display = 'none';
            allDomainTopics.slice(16).forEach(topic => {
                const card = document.createElement('div');
                card.className = 'topic-card';
                card.innerHTML = `<h4>${topic.name}</h4><p>${topic.short_description}</p>`;
                card.onclick = () => showTopicDetails(topic);
                topicsGrid.appendChild(card);
            });
        };
        section.appendChild(btn);
    }
    
    return section;
}

function showTopicDetails(topic) {
    const modal = document.getElementById('topicModal');
    const content = document.getElementById('modalContent');
    
    content.innerHTML = `
        <h1 style="font-size: 2rem; margin-bottom: 10px;">${topic.name}</h1>
        <p style="color: var(--accent); font-family: var(--font-mono); font-size: 0.8rem; margin-bottom: 20px;">${topic.id}</p>
        
        <div class="alert note" style="margin-bottom: 30px;">
            <strong>Objective:</strong> ${topic.short_description}
        </div>
        
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px;">
            <section>
                <h3 style="color: var(--accent); text-transform: uppercase; font-size: 0.8rem; margin-bottom: 10px;">Internals & Why</h3>
                <p style="font-size: 0.95rem; margin-bottom: 20px;">${topic.long_description}</p>
                <h4 style="font-size: 0.9rem; margin-bottom: 5px;">Internal Working</h4>
                <p style="font-size: 0.9rem; opacity: 0.8;">${topic.internal_working}</p>
            </section>
            
            <section>
                <h3 style="color: var(--accent); text-transform: uppercase; font-size: 0.8rem; margin-bottom: 10px;">Production Context</h3>
                <h4 style="font-size: 0.9rem; margin-bottom: 5px;">Best Practices</h4>
                <ul style="font-size: 0.9rem; opacity: 0.8; padding-left: 20px;">
                    ${topic.best_practices.map(bp => `<li>${bp}</li>`).join('')}
                </ul>
                <h4 style="font-size: 0.9rem; margin-top: 15px; margin-bottom: 5px;">Trade-offs</h4>
                <ul style="font-size: 0.9rem; opacity: 0.8; padding-left: 20px;">
                    ${topic.tradeoffs.map(to => `<li>${to}</li>`).join('')}
                </ul>
            </section>
        </div>
        
        <div style="margin-top: 40px; padding-top: 20px; border-top: 1px solid var(--border);">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                <h3 style="color: var(--accent); text-transform: uppercase; font-size: 0.8rem; margin: 0;">Technical JSON Inspection</h3>
                <button id="toggleRawJson" style="background: var(--accent); color: var(--bg-main); border: none; padding: 5px 12px; border-radius: 4px; font-weight: 600; cursor: pointer; font-size: 0.75rem;">Show Raw Data</button>
            </div>
            <pre id="rawJsonBlock" class="hidden" style="background: #000; padding: 15px; border-radius: 8px; font-size: 0.75rem; overflow-x: auto; color: #a5d6ff; border: 1px solid var(--border); line-height: 1.4;">${JSON.stringify(topic, null, 2)}</pre>
            <div style="display: flex; gap: 10px; flex-wrap: wrap; margin-top: 15px;">
                ${topic.interview_concepts.map(concept => `<span style="background: var(--bg-main); padding: 5px 12px; border-radius: 20px; font-size: 0.8rem; border: 1px solid var(--border);">${concept}</span>`).join('')}
            </div>
        </div>
    `;
    
    modal.classList.remove('hidden');

    document.getElementById('toggleRawJson').onclick = (e) => {
        const block = document.getElementById('rawJsonBlock');
        const isHidden = block.classList.contains('hidden');
        block.classList.toggle('hidden');
        e.target.innerText = isHidden ? 'Hide Raw Data' : 'Show Raw Data';
    };
}

function setupEventListeners() {
    document.querySelector('.close-modal').onclick = () => {
        document.getElementById('topicModal').classList.add('hidden');
    };
    
    window.onclick = (event) => {
        if (event.target == document.querySelector('.modal-overlay')) {
            document.getElementById('topicModal').classList.add('hidden');
        }
    };
    
    // Search functionality
    document.getElementById('topicSearch').oninput = (e) => {
        const term = e.target.value.toLowerCase();
        if (term.length < 2) return;
        
        const results = fullData.topics.filter(t => 
            t.name.toLowerCase().includes(term) || 
            t.short_description.toLowerCase().includes(term)
        ).slice(0, 20);
        
        renderSearchResults(results);
    };
}

function renderSearchResults(results) {
    const container = document.getElementById('roadmap-container');
    container.innerHTML = '<h2>Search Results</h2>';
    
    const grid = document.createElement('div');
    grid.className = 'topics-grid';
    
    results.forEach(topic => {
        const card = document.createElement('div');
        card.className = 'topic-card';
        card.innerHTML = `<h4>${topic.name}</h4><p>${topic.short_description}</p>`;
        card.onclick = () => showTopicDetails(topic);
        grid.appendChild(card);
    });
    
    container.appendChild(grid);
}

document.addEventListener('DOMContentLoaded', init);
