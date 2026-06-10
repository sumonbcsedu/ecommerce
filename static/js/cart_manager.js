document.addEventListener('DOMContentLoaded', function() {
    // Toastr Configuration
    if (typeof toastr !== 'undefined') {
        toastr.options = {
            "closeButton": true,
            "debug": false,
            "newestOnTop": true,
            "progressBar": true,
            "positionClass": "toast-top-right",
            "preventDuplicates": false,
            "onclick": null,
            "showDuration": "300",
            "hideDuration": "1000",
            "timeOut": "3000",
            "extendedTimeOut": "1000",
            "showEasing": "swing",
            "hideEasing": "linear",
            "showMethod": "fadeIn",
            "hideMethod": "fadeOut"
        };
    }

    // Helper to show toast
    window.showToast = function(message, tag) {
        if (typeof toastr === 'undefined') {
            console.log(tag + ": " + message);
            return;
        }
        
        switch(tag) {
            case 'success':
                toastr.success(message);
                break;
            case 'info':
                toastr.info(message);
                break;
            case 'warning':
                toastr.warning(message);
                break;
            case 'error':
                toastr.error(message);
                break;
            default:
                toastr.info(message);
        }
    };

    // CSRF Token Helper
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }
    const csrftoken = getCookie('csrftoken');

    // Handle Add to Cart and Increment/Decrement
    document.body.addEventListener('click', function(e) {
        const btn = e.target.closest('.update-cart') || e.target.closest('.add-to-cart-btn');
        
        if (btn) {
            const productId = btn.dataset.id;
            if (!productId) return;
            
            // Prevent double-clicks
            if (btn.disabled) {
                e.preventDefault();
                return;
            }
            
            e.preventDefault();
            
            // Check if product requires size and size is not set
            const sizeInput = document.getElementById('size-' + productId);
            if (sizeInput) {
                const sizeValue = sizeInput.value.trim();
                if (sizeValue === '' || sizeValue === 'None') {
                    showToast('Please select or enter a size for this product', 'warning');
                    sizeInput.focus();
                    return;
                }
            }
            
            // Disable button immediately after validation passes
            btn.disabled = false;
            btn.style.opacity = '0.6';
            
            let quantity = 1;
            
            if (btn.dataset.action === 'decrease') {
                quantity = -1;
            }
            
            updateCart(productId, quantity, btn);
        }
    });

    function updateCart(productId, quantity, btn) {
        const sizeInput = document.getElementById('size-' + productId);
        const sizeValue = sizeInput ? sizeInput.value.trim() : null;
    }

});
