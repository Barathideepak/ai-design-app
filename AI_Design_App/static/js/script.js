// Theme Toggle
const themeToggle = document.querySelector('.theme-toggle');
const body = document.body;

themeToggle?.addEventListener('click', () => {
    body.classList.toggle('dark-mode');
    localStorage.setItem('darkMode', body.classList.contains('dark-mode'));
});

// Load saved theme
if (localStorage.getItem('darkMode') === 'true') {
    body.classList.add('dark-mode');
}

// AI Suggestion Generator
function generateAISuggestion() {
    fetch('/get_ai_suggestion')
        .then(response => response.json())
        .then(data => {
            const suggestionBox = document.getElementById('ai-suggestion');
            if (suggestionBox) {
                suggestionBox.innerHTML = `
                    <h3>🤖 AI Recommendation</h3>
                    <p>Try ${data.style} ${data.room} – Estimated ${data.cost}</p>
                    <small>${data.description}</small>
                `;
                suggestionBox.style.animation = 'none';
                setTimeout(() => suggestionBox.style.animation = 'pulse 2s infinite', 10);
            }
        });
}

// Cost Calculator
function calculateCost() {
    const formData = new FormData(document.getElementById('estimate-form'));
    
    fetch('/calculate_estimate', {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('cost-result').innerHTML = `
            <h3>Estimated Cost: ${data.estimated_cost}</h3>
            <p>This is a preliminary estimate based on your inputs.</p>
        `;
    });
}

// Smooth Scrolling
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// Flash Message Auto-hide
setTimeout(() => {
    document.querySelectorAll('.flash').forEach(flash => {
        flash.style.opacity = '0';
        setTimeout(() => flash.remove(), 300);
    });
}, 5000);

// Form Validation
function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('input[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.style.borderColor = '#ef4444';
            isValid = false;
        } else {
            input.style.borderColor = 'rgba(255, 255, 255, 0.2)';
        }
    });
    
    return isValid;
}

// Image Upload Simulation
function simulateUpload() {
    const uploadBtn = document.getElementById('upload-btn');
    const originalText = uploadBtn.textContent;
    
    uploadBtn.textContent = 'Uploading...';
    uploadBtn.disabled = true;
    
    setTimeout(() => {
        uploadBtn.textContent = 'Upload Complete ✓';
        setTimeout(() => {
            uploadBtn.textContent = originalText;
            uploadBtn.disabled = false;
        }, 2000);
    }, 2000);
}