const API_BASE_URL = '/api';

const API = {
    async getStats() {
        try {
            const res = await fetch(`${API_BASE_URL}/stats`);
            return await res.json();
        } catch (e) {
            console.error("Stats fetch failed", e);
            return { topics: 5050, domains: 101, rels: 15050 };
        }
    },

    async getDomains() {
        try {
            const res = await fetch(`${API_BASE_URL}/domains`);
            return await res.json();
        } catch (e) {
            console.error("Domains fetch failed", e);
            return [];
        }
    },

    async getTopics(domain = 'all', query = '', domains = []) {
        try {
            const url = new URL(`${API_BASE_URL}/topics`, window.location.origin);
            if (domain !== 'all') url.searchParams.set('domain', domain);
            if (domains && domains.length > 0) url.searchParams.set('domains', domains.join(','));
            if (query) url.searchParams.set('q', query);
            const res = await fetch(url);
            return await res.json();
        } catch (e) {
            console.error("Topics fetch failed", e);
            return [];
        }
    },

    async getProjects(complexity = 'all', query = '') {
        try {
            const url = new URL(`${API_BASE_URL}/projects`, window.location.origin);
            if (complexity !== 'all') url.searchParams.set('complexity', complexity);
            if (query) url.searchParams.set('q', query);
            const res = await fetch(url);
            return await res.json();
        } catch (e) {
            console.error("Projects fetch failed", e);
            return [];
        }
    },

    async getInterviewQuestions(query = '') {
        try {
            const url = new URL(`${API_BASE_URL}/interview`, window.location.origin);
            if (query) url.searchParams.set('q', query);
            const companyFilter = document.getElementById('companyFilter');
            const company = companyFilter ? companyFilter.value : 'all';
            if (company && company !== 'all') url.searchParams.set('company', company);
            const res = await fetch(url);
            return await res.json();
        } catch (e) {
            console.error("Interview questions fetch failed", e);
            return [];
        }
    },

    // Bridge for legacy code
    async fetchData() {
        const [domains, stats] = await Promise.all([this.getDomains(), this.getStats()]);
        return { domains, topics: [], projects: [], interview_questions: [], ...stats };
    },

    async toggleProgress(type, id) {
        try {
            const res = await fetch(`${API_BASE_URL}/progress`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ type, id, user: 'Arpit' })
            });
            return await res.json();
        } catch (e) {
            console.error("Toggle progress failed", e);
            return null;
        }
    }
};
