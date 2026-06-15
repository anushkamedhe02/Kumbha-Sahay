// Custom JavaScript for Kumbh Mela Management System

console.log('Kumbh Mela Management System loaded');

// AJAX loading for single-page feel
document.addEventListener('DOMContentLoaded', function() {
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            e.preventDefault();
            const url = this.getAttribute('href');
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
        }
    })
    .catch(error => console.error('Error loading content:', error));
}