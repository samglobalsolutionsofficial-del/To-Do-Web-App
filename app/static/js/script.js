document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss flash messages after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            const closeButton = alert.querySelector('.btn-close');
            if (closeButton) {
                closeButton.click();
            }
        }, 5000);
    });

    // Add confirmation for clear all button
    const clearButton = document.querySelector('form[action*="clear_tasks"] button');
    if (clearButton) {
        clearButton.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to clear all tasks?')) {
                e.preventDefault();
            }
        });
    }

    // Add smooth scroll behavior
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Add focus effect on task input
    const taskInput = document.querySelector('input[name="title"]');
    if (taskInput) {
        taskInput.addEventListener('focus', function() {
            this.parentElement.classList.add('shadow');
        });
        taskInput.addEventListener('blur', function() {
            this.parentElement.classList.remove('shadow');
        });
    }
});
