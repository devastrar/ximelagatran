// Ximelagatran Drug Information System - Frontend JavaScript

// API Base URL
const API_BASE = '/api';

// Token management
const TokenManager = {
    getToken() {
        return localStorage.getItem('access_token');
    },
    
    setToken(token) {
        localStorage.setItem('access_token', token);
    },
    
    removeToken() {
        localStorage.removeItem('access_token');
    },
    
    isAuthenticated() {
        return !!this.getToken();
    }
};

// API client with authentication
const apiClient = {
    async request(url, options = {}) {
        const token = TokenManager.getToken();
        const headers = {
            'Content-Type': 'application/json',
            ...options.headers
        };
        
        if (token) {
            headers['Authorization'] = `Bearer ${token}`;
        }
        
        const response = await fetch(url, {
            ...options,
            headers
        });
        
        if (response.status === 401) {
            TokenManager.removeToken();
            window.location.href = '/login';
            return null;
        }
        
        return response;
    },
    
    async get(url) {
        return this.request(url, { method: 'GET' });
    },
    
    async post(url, data) {
        return this.request(url, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },
    
    async put(url, data) {
        return this.request(url, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },
    
    async delete(url) {
        return this.request(url, { method: 'DELETE' });
    }
};

// Form handlers
document.addEventListener('DOMContentLoaded', () => {
    // Login form
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', handleLogin);
    }
    
    // Signup form
    const signupForm = document.getElementById('signupForm');
    if (signupForm) {
        signupForm.addEventListener('submit', handleSignup);
    }
    
    // Drug form
    const drugForm = document.getElementById('drugForm');
    if (drugForm) {
        drugForm.addEventListener('submit', handleDrugSubmit);
    }
    
    // Delete drug button
    const deleteDrugBtn = document.getElementById('deleteDrugBtn');
    if (deleteDrugBtn) {
        deleteDrugBtn.addEventListener('click', handleDeleteDrug);
    }
    
    // Update navigation based on auth state
    updateNavigation();
});

// Handle login
async function handleLogin(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const username = formData.get('username');
    const password = formData.get('password');
    
    try {
        const response = await fetch('/token', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/x-www-form-urlencoded'
            },
            body: new URLSearchParams({ username, password })
        });
        
        if (response.ok) {
            const data = await response.json();
            TokenManager.setToken(data.access_token);
            showAlert('Login successful!', 'success');
            setTimeout(() => {
                window.location.href = '/';
            }, 500);
        } else {
            showAlert('Invalid username or password', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
    }
}

// Handle signup
async function handleSignup(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const password = formData.get('password');
    const confirmPassword = formData.get('confirm_password');
    
    if (password !== confirmPassword) {
        showAlert('Passwords do not match', 'error');
        return;
    }
    
    try {
        const response = await fetch('/api/users/', {
            method: 'POST',
            body: formData
        });
        
        if (response.ok) {
            showAlert('Account created successfully! Please login.', 'success');
            setTimeout(() => {
                window.location.href = '/login';
            }, 1000);
        } else {
            const data = await response.json();
            showAlert(data.detail || 'Error creating account', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
    }
}

// Handle drug form submission
async function handleDrugSubmit(e) {
    e.preventDefault();
    
    const formData = new FormData(e.target);
    const drugId = formData.get('drug_id');
    
    const url = drugId ? `/api/drugs/${drugId}` : '/api/drugs/';
    const method = drugId ? 'PUT' : 'POST';
    
    try {
        const response = await fetch(url, {
            method: method,
            headers: {
                'Authorization': `Bearer ${TokenManager.getToken()}`
            },
            body: formData
        });
        
        if (response.ok) {
            const data = await response.json();
            showAlert(drugId ? 'Drug updated successfully!' : 'Drug created successfully!', 'success');
            setTimeout(() => {
                window.location.href = drugId ? `/drugs/${drugId}` : '/';
            }, 500);
        } else {
            const data = await response.json();
            showAlert(data.detail || 'Error saving drug', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
    }
}

// Handle drug deletion
async function handleDeleteDrug() {
    if (!confirm('Are you sure you want to delete this drug?')) {
        return;
    }
    
    const drugId = document.getElementById('drugId').value;
    
    try {
        const response = await fetch(`/api/drugs/${drugId}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${TokenManager.getToken()}`
            }
        });
        
        if (response.ok) {
            showAlert('Drug deleted successfully!', 'success');
            setTimeout(() => {
                window.location.href = '/';
            }, 500);
        } else {
            const data = await response.json();
            showAlert(data.detail || 'Error deleting drug', 'error');
        }
    } catch (error) {
        showAlert('An error occurred. Please try again.', 'error');
    }
}

// Update navigation based on authentication state
function updateNavigation() {
    const navLinks = document.querySelector('.nav-links');
    if (!navLinks) return;
    
    if (TokenManager.isAuthenticated()) {
        // Show logout, add drug links
        const authLinks = navLinks.querySelectorAll('.auth-only');
        authLinks.forEach(link => link.style.display = 'inline');
        
        const guestLinks = navLinks.querySelectorAll('.guest-only');
        guestLinks.forEach(link => link.style.display = 'none');
        
        // Add logout handler
        const logoutLink = document.getElementById('logoutLink');
        if (logoutLink) {
            logoutLink.addEventListener('click', (e) => {
                e.preventDefault();
                TokenManager.removeToken();
                window.location.href = '/';
            });
        }
    } else {
        // Show login, signup links
        const authLinks = navLinks.querySelectorAll('.auth-only');
        authLinks.forEach(link => link.style.display = 'none');
        
        const guestLinks = navLinks.querySelectorAll('.guest-only');
        guestLinks.forEach(link => link.style.display = 'inline');
    }
}

// Show alert message
function showAlert(message, type = 'info') {
    // Remove existing alerts
    const existingAlerts = document.querySelectorAll('.alert');
    existingAlerts.forEach(alert => alert.remove());
    
    const alert = document.createElement('div');
    alert.className = `alert alert-${type}`;
    alert.textContent = message;
    
    const container = document.querySelector('.container') || document.body;
    container.insertBefore(alert, container.firstChild);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        alert.remove();
    }, 5000);
}

// Search functionality
function setupSearch() {
    const searchInput = document.getElementById('searchInput');
    if (!searchInput) return;
    
    searchInput.addEventListener('input', debounce(async (e) => {
        const query = e.target.value.toLowerCase();
        const drugCards = document.querySelectorAll('.drug-card');
        
        drugCards.forEach(card => {
            const name = card.querySelector('h3').textContent.toLowerCase();
            const genericName = card.querySelector('.generic-name').textContent.toLowerCase();
            
            if (name.includes(query) || genericName.includes(query)) {
                card.style.display = 'block';
            } else {
                card.style.display = 'none';
            }
        });
    }, 300));
}

// Utility: Debounce function
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Initialize search on page load
document.addEventListener('DOMContentLoaded', () => {
    setupSearch();
});
