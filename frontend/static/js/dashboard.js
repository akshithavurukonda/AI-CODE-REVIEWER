// Dashboard JavaScript

// Menu navigation
document.querySelectorAll('.menu-item').forEach(item => {
    item.addEventListener('click', function(e) {
        e.preventDefault();
        
        // Remove active class from all items
        document.querySelectorAll('.menu-item').forEach(i => i.classList.remove('active'));
        
        // Add active class to clicked item
        this.classList.add('active');
        
        // Get the target section
        const target = this.getAttribute('href');
        const section = document.querySelector(target);
        
        if (section) {
            section.scrollIntoView({ behavior: 'smooth' });
        }
    });
});

// Handle code upload form
const uploadForm = document.getElementById('upload-form');
if (uploadForm) {
    uploadForm.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const formData = {
            title: document.getElementById('title').value,
            code_content: document.getElementById('code_content').value,
            language: document.getElementById('language').value,
            description: document.getElementById('description').value
        };
        
        try {
            const response = await fetch('/api/snippets/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': getCookie('csrftoken')
                },
                body: JSON.stringify(formData)
            });
            
            if (response.ok) {
                const data = await response.json();
                showUploadResult(data);
                uploadForm.reset();
                showNotification('Code uploaded and analyzed successfully!', 'success');
            } else {
                throw new Error('Upload failed');
            }
        } catch (error) {
            console.error('Error:', error);
            showNotification('Error uploading code. Please try again.', 'error');
        }
    });
}

// Show upload result
function showUploadResult(data) {
    const resultDiv = document.getElementById('upload-result');
    const resultContent = document.getElementById('result-content');
    
    let html = `
        <div class="result-card">
            <h4>${data.title}</h4>
            <p><strong>Language:</strong> ${data.language}</p>
            <p><strong>Created:</strong> ${new Date(data.created_at).toLocaleDateString()}</p>
    `;
    
    if (data.issue_analysis) {
        const analysis = data.issue_analysis;
        html += `
            <div class="analysis-details">
                <h5>Analysis Results:</h5>
                <div class="analysis-item">
                    <strong>Security Issues:</strong> ${analysis.security_issues}
                </div>
                <div class="analysis-item">
                    <strong>Performance Issues:</strong> ${analysis.performance_issues}
                </div>
                <div class="analysis-item">
                    <strong>Code Quality Score:</strong> ${analysis.overall_quality}/100
                </div>
            </div>
        `;
    }
    
    html += '</div>';
    resultContent.innerHTML = html;
    resultDiv.style.display = 'block';
}

// View snippet details
function viewSnippet(snippetId) {
    fetch(`/api/snippets/${snippetId}/`, {
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        const modalBody = document.getElementById('modal-body');
        
        let html = `
            <h2>${data.title}</h2>
            <p><strong>Language:</strong> ${data.language}</p>
            <p><strong>Created:</strong> ${new Date(data.created_at).toLocaleDateString()}</p>
            <h3>Code:</h3>
            <pre><code>${escapeHtml(data.code_content)}</code></pre>
        `;
        
        if (data.issue_analysis) {
            html += `
                <h3>Analysis:</h3>
                <p><strong>Quality Score:</strong> ${data.issue_analysis.overall_quality}/100</p>
                <p><strong>Security Issues:</strong> ${data.issue_analysis.security_issues}</p>
            `;
        }
        
        if (data.reviews && data.reviews.length > 0) {
            html += '<h3>Reviews:</h3>';
            data.reviews.forEach(review => {
                html += `
                    <div class="review-item">
                        <p><strong>${review.reviewer_username}</strong> - ${review.severity}</p>
                        <p>${review.review_text}</p>
                    </div>
                `;
            });
        }
        
        modalBody.innerHTML = html;
        document.getElementById('snippet-modal').style.display = 'flex';
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Error loading snippet details', 'error');
    });
}

// Analyze snippet
function analyzeSnippet(snippetId) {
    fetch(`/api/snippets/${snippetId}/`, {
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        const modalBody = document.getElementById('modal-body');
        
        let html = `
            <h2>Analysis: ${data.title}</h2>
        `;
        
        if (data.issue_analysis) {
            const analysis = data.issue_analysis;
            html += `
                <div class="analysis-report">
                    <div class="quality-score-large">
                        <h3>Overall Quality Score</h3>
                        <div class="score-circle">${analysis.overall_quality}</div>
                        <span>/100</span>
                    </div>
                    
                    <div class="analysis-section">
                        <h3>Security Issues</h3>
                        <p>${analysis.security_issues}</p>
                    </div>
                    
                    <div class="analysis-section">
                        <h3>Performance Issues</h3>
                        <p>${analysis.performance_issues}</p>
                    </div>
                    
                    <div class="analysis-section">
                        <h3>Code Style Issues</h3>
                        <p>${analysis.code_style_issues}</p>
                    </div>
                    
                    <div class="analysis-section">
                        <h3>Logic Errors</h3>
                        <p>${analysis.logic_errors}</p>
                    </div>
                    
                    <div class="analysis-section">
                        <h3>Suggestions</h3>
                        <p>${analysis.suggestions}</p>
                    </div>
                </div>
            `;
        } else {
            html += '<p>Analysis not available yet. Please try again later.</p>';
        }
        
        modalBody.innerHTML = html;
        document.getElementById('snippet-modal').style.display = 'flex';
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Error analyzing snippet', 'error');
    });
}

// Close modal
function closeModal() {
    document.getElementById('snippet-modal').style.display = 'none';
}

// Close modal when clicking outside
document.getElementById('snippet-modal')?.addEventListener('click', function(e) {
    if (e.target === this) {
        closeModal();
    }
});

// Utility functions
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

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Load dashboard stats on page load
document.addEventListener('DOMContentLoaded', function() {
    loadDashboardStats();
    
    // Add CSS for modal and other styles
    const style = document.createElement('style');
    style.textContent = `
        .analysis-report {
            margin-top: 1.5rem;
        }
        
        .analysis-section {
            margin: 1.5rem 0;
            padding: 1rem;
            background-color: #f9fafb;
            border-radius: 8px;
            border-left: 4px solid #6366f1;
        }
        
        .analysis-section h3 {
            margin-top: 0;
            color: #1f2937;
            font-size: 1.1rem;
        }
        
        .quality-score-large {
            text-align: center;
            padding: 2rem;
            background: linear-gradient(135deg, #6366f1, #ec4899);
            color: white;
            border-radius: 8px;
            margin-bottom: 1.5rem;
        }
        
        .quality-score-large h3 {
            margin-top: 0;
        }
        
        .score-circle {
            font-size: 3rem;
            font-weight: bold;
            margin: 1rem 0;
        }
        
        .result-card {
            padding: 1rem;
            background-color: #f9fafb;
            border-radius: 8px;
            border-left: 4px solid #10b981;
        }
        
        .analysis-details {
            margin-top: 1rem;
        }
        
        .analysis-item {
            padding: 0.5rem 0;
            border-bottom: 1px solid #e5e7eb;
        }
        
        .analysis-item:last-child {
            border-bottom: none;
        }
        
        .review-item {
            padding: 1rem;
            background-color: #f9fafb;
            border-radius: 4px;
            margin: 0.5rem 0;
            border-left: 3px solid #6366f1;
        }
    `;
    document.head.appendChild(style);
});

function loadDashboardStats() {
    fetch('/api/dashboard/stats/', {
        headers: {
            'X-CSRFToken': getCookie('csrftoken')
        }
    })
    .then(response => response.json())
    .then(data => {
        console.log('Dashboard stats:', data);
    })
    .catch(error => {
        console.error('Error loading dashboard stats:', error);
    });
}
