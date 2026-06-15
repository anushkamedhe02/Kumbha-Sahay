// Custom JavaScript for Kumbh Mela Management System

console.log('Kumbh Mela Management System loaded');

// AJAX loading for single-page feel
document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    navLinks.forEach(link => {
        // Skip links that should not be handled via AJAX
        if (link.hasAttribute('data-no-ajax') || link.href.includes('/admin') || link.getAttribute('data-bs-toggle')) return;
        link.addEventListener('click', function(e) {
            // Only handle same-origin relative links
            const url = this.getAttribute('href');
            if (!url || url.startsWith('http') || url.startsWith('#')) return;
            e.preventDefault();
            loadContent(url);
            // Update URL without reload
            history.pushState(null, '', url);
        });
    });

    // Handle back/forward buttons
    window.addEventListener('popstate', function() {
        loadContent(window.location.pathname);
    });
});

function loadContent(url) {
    fetch(url, {
        headers: {
            'X-Requested-With': 'XMLHttpRequest',
        }
    })
    .then(response => response.text())
    .then(html => {
        // Extract the main content from the HTML
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');
        const newContent = doc.querySelector('#main-content');
        if (newContent) {
            document.querySelector('#main-content').innerHTML = newContent.innerHTML;
            // Re-run any inline scripts in loaded content
            const scripts = newContent.querySelectorAll('script');
            scripts.forEach(s => {
                const el = document.createElement('script');
                if (s.src) el.src = s.src;
                else el.textContent = s.textContent;
                document.body.appendChild(el);
            });
        }
    })
    .catch(error => console.error('Error loading content:', error));
}

// Helper to perform admin emergency actions
async function emergencyAction(url, data) {
    const body = new FormData();
    for (const k in data) body.append(k, data[k]);
    const res = await fetch(url, { method: 'POST', headers: { 'X-Requested-With': 'XMLHttpRequest' }, body });
    return res.json();
}

// Delegate events for admin dashboard actions
document.addEventListener('click', function(e){
    if (e.target.matches('.assign-btn')) {
        const id = e.target.dataset.id;
        const assignee = prompt('Assign to (name/phone):');
        if (!assignee) return;
        emergencyAction('/emergency/action/assign/', { id: id, assignee: assignee })
            .then(r => { if (r.status === 'ok') { showToast('Assigned'); const row = document.querySelector('[data-emergency-id="'+id+'"]'); if (row) row.querySelector('.em-status').textContent='in_progress'; } else showToast('Failed'); });
    }
    if (e.target.matches('.mark-inprogress')) {
        const id = e.target.dataset.id;
        emergencyAction('/emergency/action/update_status/', { id: id, status: 'in_progress' })
            .then(r => { if (r.status === 'ok') { showToast('Marked in progress'); const row = document.querySelector('[data-emergency-id="'+id+'"]'); if (row) row.querySelector('.em-status').textContent='in_progress'; } else showToast('Failed'); });
    }
    if (e.target.matches('.mark-resolved')) {
        const id = e.target.dataset.id;
        emergencyAction('/emergency/action/update_status/', { id: id, status: 'resolved' })
            .then(r => { if (r.status === 'ok') { showToast('Marked resolved'); const row = document.querySelector('[data-emergency-id="'+id+'"]'); if (row) row.querySelector('.em-status').textContent='resolved'; } else showToast('Failed'); });
    }
});