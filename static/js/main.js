document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('searchInput');
    const categorySelect = document.getElementById('categorySelect');
    const searchBtn = document.getElementById('searchBtn');
    const talksList = document.getElementById('talksList');

    // Make initial fetch to populate the schedule
    fetchTalks();

    // Event listeners for search
    searchBtn.addEventListener('click', () => {
        fetchTalks(searchInput.value, categorySelect.value);
    });

    searchInput.addEventListener('keyup', (e) => {
        if(e.key === 'Enter') {
            fetchTalks(searchInput.value, categorySelect.value);
        }
    });

    categorySelect.addEventListener('change', () => {
        fetchTalks(searchInput.value, categorySelect.value);
    });

    /**
     * Fetch talks from the Flask API endpoint
     */
    function fetchTalks(query = '', category = '') {
        talksList.innerHTML = '<p style="text-align:center; padding: 40px; color: #5f6368;">Fetching latest schedule...</p>';
        const url = `/api/talks?search=${encodeURIComponent(query)}&category=${encodeURIComponent(category)}`;
        
        fetch(url)
            .then(res => res.json())
            .then(data => {
                renderTalks(data);
            })
            .catch(err => {
                console.error('Error fetching talks:', err);
                talksList.innerHTML = '<p style="text-align:center;color:red; padding: 40px;">Failed to load schedule. Try checking your connection.</p>';
            });
    }

    /**
     * Render the JSON array of talks to HTML
     */
    function renderTalks(talks) {
        talksList.innerHTML = '';
        
        if(talks.length === 0) {
            talksList.innerHTML = `
                <div style="text-align:center; padding: 60px; background: white; border-radius: 16px; box-shadow: 0 4px 15px rgba(0,0,0,0.05);">
                    <h3 style="color: #202124; font-size: 1.5rem; margin-bottom: 10px;">No talks found</h3>
                    <p style="color: #5f6368;">No sessions match your search criteria. Please try a different term or category.</p>
                </div>
            `;
            return;
        }

        talks.forEach((t, index) => {
            const card = document.createElement('div');
            // Adding staggered animation fade-in effect
            card.style.animation = `fadeIn 0.5s ease forwards ${index * 0.05}s`;
            card.style.opacity = '0';
            
            card.className = `talk-card ${t.is_break ? 'break' : ''} ${t.category === '2' ? 'cat-2' : ''}`;
            
            if (t.is_break) {
                card.innerHTML = `
                    <div class="talk-time">${t.time}</div>
                    <div class="talk-content">
                        <h3 class="talk-title">🍔 ${t.title}</h3>
                        <p class="talk-desc" style="margin-bottom:0;">${t.description}</p>
                    </div>
                `;
            } else {
                let speakersHtml = '';
                t.speakers.forEach(s => {
                    const initials = s.first_name[0] + s.last_name[0];
                    speakersHtml += `
                        <div class="speaker">
                            <div class="speaker-avatar">${initials}</div>
                            <a href="${s.linkedin}" target="_blank" rel="noopener noreferrer">${s.first_name} ${s.last_name}</a>
                        </div>
                    `;
                });

                card.innerHTML = `
                    <div class="talk-time">🕒 ${t.time}</div>
                    <div class="talk-content">
                        <h3 class="talk-title">${t.title}</h3>
                        <p class="talk-desc">${t.description}</p>
                        <div class="speakers">
                            ${speakersHtml}
                        </div>
                    </div>
                    <div class="badges">
                        <span class="badge ${t.category === '2' ? 'cat-2' : ''}">Category ${t.category}</span>
                    </div>
                `;
            }
            talksList.appendChild(card);
        });
    }
});

// Add keyframes for fadeIn dynamically since we used it up there
const style = document.createElement('style');
style.textContent = `
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
`;
document.head.appendChild(style);
