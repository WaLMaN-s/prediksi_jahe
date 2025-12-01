// main.js - Main JavaScript file for Ginger Price Prediction Web Application

document.addEventListener('DOMContentLoaded', function() {
    // Initialize navigation
    initNavigation();
    
    // Initialize any interactive elements
    initInteractiveElements();
});

function initNavigation() {
    // Add active class to current page in navigation
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');
    
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
}

function initInteractiveElements() {
    // Add any interactive functionality here
    // For example, collapsible sections, tooltips, etc.
    
    // Initialize charts if on relevant pages
    if (document.getElementById('priceChart')) {
        initCharts();
    }
    
    // Initialize form validations
    initFormValidations();
}

function initCharts() {
    // This function is for initializing charts when needed
    // Actual chart initialization is done in individual templates
    console.log('Charts initialized');
}

function initFormValidations() {
    // Add form validation functionality
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            // Add validation logic here if needed
            // Currently handled in individual templates
        });
    });
}

// Utility functions
function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.innerHTML = `
        <span>${message}</span>
        <button class="close-btn">&times;</button>
    `;
    
    // Add to page
    document.body.appendChild(notification);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        notification.remove();
    }, 5000);
    
    // Add close functionality
    notification.querySelector('.close-btn').addEventListener('click', () => {
        notification.remove();
    });
}

function setLoading(button, loading = true) {
    if (loading) {
        button.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Memproses...';
        button.disabled = true;
    } else {
        // Restore original button text
        const originalText = button.getAttribute('data-original-text');
        button.innerHTML = originalText || button.innerHTML;
        button.disabled = false;
    }
}

// API utility functions
async function apiCall(endpoint, method = 'GET', data = null) {
    const options = {
        method: method,
        headers: {
            'Content-Type': 'application/json',
        }
    };
    
    if (data) {
        options.body = JSON.stringify(data);
    }
    
    try {
        const response = await fetch(endpoint, options);
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        return await response.json();
    } catch (error) {
        console.error('API call error:', error);
        throw error;
    }
}