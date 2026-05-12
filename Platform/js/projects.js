/**
 * Project Bank Controller
 */

const projectState = {
    query: '',
    complexity: 'all'
};

async function initProjects() {
    await renderProjects();
    setupProjectControls();
}

async function renderProjects() {
    const container = document.getElementById('projects-container');
    container.innerHTML = `
        <div class="projects-list-skeleton">
            ${Array(5).fill(0).map(() => '<div class="skeleton" style="height: 100px; margin-bottom: 16px; border-radius: 12px;"></div>').join('')}
        </div>
    `;

    const projects = await API.getProjects(projectState.complexity, projectState.query);
    
    container.innerHTML = '';
    if (projects.length === 0) {
        container.innerHTML = `<div class="empty-state">No projects found matching your criteria.</div>`;
        return;
    }

    projects.forEach(project => {
        const card = createProjectCard(project);
        container.appendChild(card);
    });
}

function createProjectCard(project) {
    const div = document.createElement('div');
    div.className = `project-row card${project.completed ? ' completed' : ''}`;
    div.innerHTML = `
        <div class="project-summary">
            <div style="display: flex; align-items: center; gap: 16px; flex: 1;">
                <button class="complete-btn ${project.completed ? 'active' : ''}" title="Mark as Finished">
                    <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7"></path></svg>
                </button>
                <div style="flex: 1;">
                    <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 4px;">
                        <h3 style="margin: 0; font-size: 1.1rem;">${project.name}</h3>
                        <span class="badge badge-indigo">${project.complexity}</span>
                    </div>
                    <p style="margin: 0; color: var(--text-muted); font-size: 0.85rem;">Architecture: ${project.architecture}</p>
                </div>
            </div>
            <button class="btn btn-outline btn-sm expand-btn">View Blueprint</button>
        </div>
        <div class="project-details" style="display: none; padding-top: 20px; margin-top: 20px; border-top: 1px solid var(--border);">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 24px;">
                <div>
                    <h5 style="margin-bottom: 8px;">Scalability Pattern</h5>
                    <p style="font-size: 0.85rem; color: var(--text-muted);">${project.scalability}</p>
                </div>
                <div>
                    <h5 style="margin-bottom: 8px;">Security Controls</h5>
                    <p style="font-size: 0.85rem; color: var(--text-muted);">${project.security}</p>
                </div>
            </div>
            <div style="margin-top: 16px;">
                <h5 style="margin-bottom: 8px;">Deployment Strategy</h5>
                <p style="font-size: 0.85rem; color: var(--text-muted);">${project.deployment}</p>
            </div>
            <div style="margin-top: 20px; padding: 12px; background: var(--bg-surface); border-radius: 8px; font-family: monospace; font-size: 0.75rem;">
                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;">
                    <span style="color: var(--text-muted);">BLUEPRINT_JSON</span>
                    <button class="copy-btn" style="background: none; border: none; color: var(--primary); cursor: pointer; font-size: 0.7rem;">Copy JSON</button>
                </div>
                <pre style="margin: 0; overflow-x: auto;">${JSON.stringify(project, null, 2)}</pre>
            </div>
        </div>
    `;

    div.querySelector('.complete-btn').onclick = async (e) => {
        e.stopPropagation();
        const res = await API.toggleProgress('project', project.id);
        if (res) {
            div.classList.toggle('completed');
            e.currentTarget.classList.toggle('active');
        }
    };

    div.querySelector('.expand-btn').addEventListener('click', (e) => {
        const details = div.querySelector('.project-details');
        const isHidden = details.style.display === 'none';
        details.style.display = isHidden ? 'block' : 'none';
        e.target.innerText = isHidden ? 'Hide Blueprint' : 'View Blueprint';
    });

    div.querySelector('.copy-btn').addEventListener('click', (e) => {
        navigator.clipboard.writeText(JSON.stringify(project, null, 2));
        e.target.innerText = 'Copied!';
        setTimeout(() => e.target.innerText = 'Copy JSON', 2000);
    });

    return div;
}

function setupProjectControls() {
    const searchInput = document.getElementById('projectSearch');
    const complexityFilter = document.getElementById('complexityFilter');

    searchInput.addEventListener('input', (e) => {
        projectState.query = e.target.value.toLowerCase();
        renderProjects();
    });

    complexityFilter.addEventListener('change', (e) => {
        projectState.complexity = e.target.value;
        renderProjects();
    });
}

document.addEventListener('DOMContentLoaded', initProjects);
