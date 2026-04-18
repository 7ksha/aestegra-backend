// Shared utility functions for all admin pages
function getToken() {
    return localStorage.getItem('access_token');
}

function logout() {
    localStorage.removeItem('access_token');
    window.location.href = '/admin';
}

// Check authentication on page load
document.addEventListener('DOMContentLoaded', () => {
    const token = getToken();
    if (!token && window.location.pathname !== '/admin') {
        window.location.href = '/admin';
    }
});