// FashionHub Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all components
    initCartCounter();
    initSearchFunctionality();
    initProductFilters();
    initSmoothScrolling();
    initLoadingStates();
    initTooltips();
});

// Cart Counter Update
function initCartCounter() {
    // Update cart counter in navigation
    const cartBadge = document.querySelector('.navbar-nav .badge');
    if (cartBadge) {
        // This would typically be updated via AJAX when items are added to cart
        // For now, we'll just show a static number
        cartBadge.textContent = '0';
    }
}

// Search Functionality
function initSearchFunctionality() {
    const searchForm = document.querySelector('form[action*="products"]');
    if (searchForm) {
        const searchInput = searchForm.querySelector('input[name="search"]');
        const searchButton = searchForm.querySelector('button[type="submit"]');
        
        // Add search suggestions
        searchInput.addEventListener('input', function() {
            if (this.value.length > 2) {
                showSearchSuggestions(this.value);
            } else {
                hideSearchSuggestions();
            }
        });
        
        // Add search button loading state
        searchButton.addEventListener('click', function() {
            this.innerHTML = '<span class="loading"></span> Searching...';
            setTimeout(() => {
                this.innerHTML = '<i class="fas fa-search"></i>';
            }, 2000);
        });
    }
}

// Product Filters
function initProductFilters() {
    const categoryFilter = document.querySelector('select[name="category"]');
    const searchInput = document.querySelector('input[name="search"]');
    
    if (categoryFilter) {
        categoryFilter.addEventListener('change', function() {
            // Auto-submit form when category changes
            this.closest('form').submit();
        });
    }
    
    if (searchInput) {
        // Add debounced search
        let searchTimeout;
        searchInput.addEventListener('input', function() {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                if (this.value.length > 2 || this.value.length === 0) {
                    this.closest('form').submit();
                }
            }, 500);
        });
    }
}

// Smooth Scrolling
function initSmoothScrolling() {
    // Smooth scroll for anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
}

// Loading States
function initLoadingStates() {
    // Add loading states to buttons
    document.querySelectorAll('.btn').forEach(button => {
        button.addEventListener('click', function() {
            if (!this.classList.contains('btn-outline')) {
                const originalText = this.innerHTML;
                this.innerHTML = '<span class="loading"></span> Loading...';
                this.disabled = true;
                
                // Reset after a delay (in real app, this would be after the action completes)
                setTimeout(() => {
                    this.innerHTML = originalText;
                    this.disabled = false;
                }, 2000);
            }
        });
    });
}

// Tooltips
function initTooltips() {
    // Initialize Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

// Search Suggestions (Mock)
function showSearchSuggestions(query) {
    // This would typically fetch suggestions from the server
    const suggestions = [
        'Women\'s Dress',
        'Men\'s Shirt',
        'Children\'s Shoes',
        'Summer Collection',
        'Winter Jacket'
    ].filter(item => item.toLowerCase().includes(query.toLowerCase()));
    
    // Create suggestions dropdown
    let suggestionsHtml = '';
    suggestions.forEach(suggestion => {
        suggestionsHtml += `<div class="suggestion-item">${suggestion}</div>`;
    });
    
    // Show suggestions (implementation would depend on your UI)
    console.log('Search suggestions:', suggestions);
}

function hideSearchSuggestions() {
    // Hide suggestions dropdown
    console.log('Hiding search suggestions');
}

// Add to Cart Animation
function addToCartAnimation(productId) {
    const button = document.querySelector(`[data-product-id="${productId}"]`);
    if (button) {
        button.innerHTML = '<span class="loading"></span> Adding...';
        button.disabled = true;
        
        setTimeout(() => {
            button.innerHTML = '<i class="fas fa-check"></i> Added!';
            button.classList.remove('btn-primary');
            button.classList.add('btn-success');
            
            setTimeout(() => {
                button.innerHTML = '<i class="fas fa-shopping-cart me-2"></i>Add to Cart';
                button.classList.remove('btn-success');
                button.classList.add('btn-primary');
                button.disabled = false;
            }, 1500);
        }, 1000);
    }
}

// Quantity Input Validation
function validateQuantity(input) {
    const value = parseInt(input.value);
    const min = parseInt(input.min);
    const max = parseInt(input.max);
    
    if (value < min) {
        input.value = min;
    } else if (value > max) {
        input.value = max;
    }
}

// Price Formatting
function formatPrice(price) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(price);
}

// Responsive Navigation
function toggleMobileMenu() {
    const navbarCollapse = document.querySelector('.navbar-collapse');
    if (navbarCollapse) {
        navbarCollapse.classList.toggle('show');
    }
}

// Image Lazy Loading
function initLazyLoading() {
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });
    
    images.forEach(img => imageObserver.observe(img));
}

// Form Validation
function validateForm(form) {
    const inputs = form.querySelectorAll('input[required], select[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('is-invalid');
            isValid = false;
        } else {
            input.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}

// Toast Notifications
function showToast(message, type = 'info') {
    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    toast.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
    toast.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(toast);
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        if (toast.parentNode) {
            toast.remove();
        }
    }, 5000);
}

// Export functions for use in templates
window.FashionHub = {
    addToCartAnimation,
    validateQuantity,
    formatPrice,
    toggleMobileMenu,
    validateForm,
    showToast
};