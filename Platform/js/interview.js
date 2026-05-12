/**
 * Interview Prep Controller
 */

async function initInterview() {
    await renderQuestions();
    setupInterviewControls();
}

async function renderQuestions() {
    const container = document.getElementById('interview-container');
    container.innerHTML = `
        <div class="skeleton-list">
            ${Array(4).fill(0).map(() => '<div class="skeleton" style="height: 120px; margin-bottom: 20px; border-radius: 12px;"></div>').join('')}
        </div>
    `;

    const q = document.getElementById('interviewSearch').value.toLowerCase();
    const questions = await API.getInterviewQuestions(q);

    container.innerHTML = '';
    if (questions.length === 0) {
        container.innerHTML = `<div class="empty-state">No interview questions found for "${q}".</div>`;
        return;
    }

    questions.forEach(question => {
        container.appendChild(createQuestionCard(question));
    });
}

function createQuestionCard(q) {
    const div = document.createElement('div');
    div.className = `interview-card card${q.completed ? ' completed' : ''}`;
    div.innerHTML = `
        <div class="interview-header">
            <div style="display: flex; align-items: center; gap: 12px;">
                <button class="complete-btn ${q.completed ? 'active' : ''}" title="Mark as Mastered">
                    <svg width="18" height="18" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2.5" d="M5 13l4 4L19 7"></path></svg>
                </button>
                <h3>${q.name}</h3>
            </div>
            <div class="company-tags">
                ${(q.company_relevance || []).map(c => `<span class="badge badge-indigo">${c}</span>`).join('')}
            </div>
        </div>
        <p class="question-text">${q.description}</p>
        
        <div class="interview-solution" style="display: none; margin-top: 24px; padding-top: 24px; border-top: 1px solid var(--border);">
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 30px;">
                <div class="solution-hints">
                    <h5 style="color: var(--primary); margin-bottom: 12px;">Key Implementation Points</h5>
                    <ul style="font-size: 0.85rem; padding-left: 20px; color: var(--text-muted);">
                        ${(q.expected_answers || []).map(point => `<li>${point}</li>`).join('')}
                    </ul>
                </div>
                <div class="solution-approach">
                    <h5 style="color: var(--success); margin-bottom: 12px;">Tech Lead Approach</h5>
                    <p style="font-size: 0.85rem; color: var(--text-muted); line-height: 1.6;">
                        ${(q.hints || []).join(' ')}
                    </p>
                </div>
            </div>
        </div>

        <div class="interview-footer" style="margin-top: 20px; display: flex; justify-content: space-between; align-items: center;">
            <div class="related-topics" style="display: flex; gap: 8px;">
                ${(q.related_topics || []).map(t => `<span style="font-size: 0.7rem; color: var(--text-muted);">#${t}</span>`).join('')}
            </div>
            <button class="btn btn-outline btn-sm toggle-solution">Reveal Solution</button>
        </div>
    `;

    div.querySelector('.complete-btn').onclick = async (e) => {
        e.stopPropagation();
        const res = await API.toggleProgress('interview', q.id);
        if (res) {
            div.classList.toggle('completed');
            e.currentTarget.classList.toggle('active');
        }
    };

    div.querySelector('.toggle-solution').addEventListener('click', (e) => {
        const sol = div.querySelector('.interview-solution');
        const isHidden = sol.style.display === 'none';
        sol.style.display = isHidden ? 'block' : 'none';
        e.target.innerText = isHidden ? 'Hide Solution' : 'Reveal Solution';
        e.target.classList.toggle('btn-primary', isHidden);
    });

    return div;
}

function setupInterviewControls() {
    const searchInput = document.getElementById('interviewSearch');
    const companyFilter = document.getElementById('companyFilter');
    let timeout;
    searchInput.addEventListener('input', () => {
        clearTimeout(timeout);
        timeout = setTimeout(renderQuestions, 300);
    });
    if (companyFilter) {
        companyFilter.addEventListener('change', renderQuestions);
    }
}

document.addEventListener('DOMContentLoaded', initInterview);
