document.addEventListener('DOMContentLoaded', () => {
    const chatbox = document.getElementById('chatbox');
    const userInput = document.getElementById('userInput');
    const sendBtn = document.getElementById('sendBtn');
    
    // Settings elements
    const settingsBtn = document.getElementById('settingsBtn');
    const closeSettings = document.getElementById('closeSettings');
    const settingsModal = document.getElementById('settingsModal');
    const moodSelect = document.getElementById('moodSelect');
    const personalitySelect = document.getElementById('personalitySelect');
    const judgeModeToggle = document.getElementById('judgeModeToggle');
    
    // Suggestion chips
    const suggestionChips = document.querySelectorAll('.suggestion-chip');

    // Speech Recognition Setup
    const micBtn = document.getElementById('micBtn');
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    let recognition = null;
    let isRecording = false;

    if (SpeechRecognition) {
        recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = true;
        recognition.lang = 'en-US';

        recognition.onstart = () => {
            isRecording = true;
            micBtn.classList.add('recording');
            micBtn.querySelector('.material-icons-round').style.color = '#ff4136';
            userInput.placeholder = "Listening... Speak now!";
        };

        recognition.onresult = (event) => {
            let finalTranscript = '';
            let interimTranscript = '';
            for (let i = event.resultIndex; i < event.results.length; ++i) {
                let text = event.results[i][0].transcript;
                // Forcefully correct common speech-to-text mistakes for the word "pak"
                text = text.replace(/\b(buck|pack|puck|poc|pac|park|bock|back|pock|bug|pug)\b/gi, 'pak');
                // The browser sometimes censors "pak" as a swear word and outputs asterisks. Un-censor it!
                text = text.replace(/\*{2,}/g, 'pak');
                
                if (event.results[i].isFinal) {
                    finalTranscript += text;
                } else {
                    interimTranscript += text;
                }
            }
            if (finalTranscript !== '') {
                userInput.value = finalTranscript;
            } else {
                userInput.value = interimTranscript;
            }
        };

        recognition.onerror = (event) => {
            console.error("Speech recognition error:", event.error);
            resetMicUI();
            
            if (event.error === 'not-allowed') {
                alert("Microphone access was denied. Please allow microphone permissions in your browser settings.");
            } else if (event.error === 'no-speech') {
                // The API couldn't understand the nonsense! Let's fake it for fun.
                const nonsenseWords = ["guluguluglu", "blablblablbaa", "shhhhhkhh", "weeeee", "hurrrrgh"];
                userInput.value = nonsenseWords[Math.floor(Math.random() * nonsenseWords.length)];
                handleSend(); // Auto send the faked nonsense
            } else {
                userInput.placeholder = "Mic error: " + event.error;
            }
        };

        recognition.onend = () => {
            isRecording = false;
            resetMicUI();
            if (userInput.value.trim() !== '' && userInput.value !== 'Listening... Speak now!') {
                handleSend(); // auto send
            }
        };

        micBtn.addEventListener('click', () => {
            if (isRecording) {
                recognition.stop();
            } else {
                userInput.value = ''; // clear input before listening
                try {
                    recognition.start();
                } catch(e) {
                    console.error("Failed to start speech recognition", e);
                    recognition.stop();
                    setTimeout(() => recognition.start(), 100);
                }
            }
        });
    } else {
        micBtn.style.display = 'none';
        console.warn("Speech Recognition API not supported in this browser.");
    }

    function resetMicUI() {
        micBtn.classList.remove('recording');
        micBtn.querySelector('.material-icons-round').style.color = 'var(--text-secondary)';
        userInput.placeholder = "Type or say nonsense...";
    }

    // Toggle Settings
    settingsBtn.addEventListener('click', () => {
        settingsModal.classList.add('active');
    });

    closeSettings.addEventListener('click', () => {
        settingsModal.classList.remove('active');
    });

    // Toggle magical theme for Judge Mode
    judgeModeToggle.addEventListener('change', (e) => {
        if (e.target.checked) {
            document.body.classList.add('judge-mode-theme');
            document.querySelector('.header-title').textContent = "Pakify (Inspection Mode ✨)";
            appendAIMessage({
                interpretation: "Honk honk! The judges have arrived...!",
                footnote: "Switching to explicit inspection protocols.",
                moodLabel: "Judge Mode Enabled ✨"
            });
        } else {
            document.body.classList.remove('judge-mode-theme');
            document.querySelector('.header-title').textContent = "Pakify";
        }
    });

    // Close on click outside
    settingsModal.addEventListener('click', (e) => {
        if (e.target === settingsModal) {
            settingsModal.classList.remove('active');
        }
    });

    // Handling send
    const handleSend = () => {
        const text = userInput.value.trim();
        if (!text) return;

        appendUserMessage(text);
        userInput.value = '';
        
        // Remove suggestions once the user starts chatting
        const suggestionsDiv = document.querySelector('.suggestions');
        if (suggestionsDiv) {
            suggestionsDiv.style.opacity = '0';
            setTimeout(() => suggestionsDiv.style.display = 'none', 300);
        }

        showTypingIndicator();

        fetch('/api/pakify', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                text: text,
                mood: moodSelect.value,
                personality: personalitySelect.value,
                judge: judgeModeToggle.checked
            })
        })
        .then(res => res.json())
        .then(data => {
            setTimeout(() => {
                removeTypingIndicator();
                appendAIMessage(data);
            }, 600 + Math.random() * 600); // Simulate thinking time
        })
        .catch(err => {
            console.error(err);
            removeTypingIndicator();
            appendAIMessage({
                interpretation: "My circuits are fried. The void answers with silence.",
                footnote: "A 500 server error, probably.",
                moodLabel: "Technically Broken"
            });
        });
    };

    sendBtn.addEventListener('click', handleSend);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') handleSend();
    });

    suggestionChips.forEach(chip => {
        chip.addEventListener('click', () => {
            userInput.value = chip.textContent;
            handleSend();
        });
    });

    // Chat rendering functions
    function appendUserMessage(text) {
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message user-message';
        msgDiv.innerHTML = `
            <div class="avatar">
                <span class="material-icons-round">person</span>
            </div>
            <div class="bubble">
                <p>${escapeHTML(text)}</p>
            </div>
        `;
        chatbox.appendChild(msgDiv);
        scrollToBottom();
    }

    function appendAIMessage(data) {
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message ai-message';
        
        msgDiv.innerHTML = `
            <div class="avatar" style="background: transparent;">
                <img src="avatar.jpg" alt="AI" style="width: 100%; height: 100%; object-fit: cover; border-radius: 50%;">
            </div>
            <div class="bubble">
                <div class="mood-label">${escapeHTML(data.moodLabel)}</div>
                <p class="interpretation">${escapeHTML(data.interpretation)}</p>
                <div class="footnote">${escapeHTML(data.footnote)}</div>
            </div>
        `;
        chatbox.appendChild(msgDiv);
        scrollToBottom();
    }

    function showTypingIndicator() {
        const msgDiv = document.createElement('div');
        msgDiv.className = 'message ai-message';
        msgDiv.id = 'typingIndicator';
        msgDiv.innerHTML = `
            <div class="avatar" style="background: transparent;">
                <img src="avatar.jpg" alt="AI" style="width: 100%; height: 100%; object-fit: cover; border-radius: 50%;">
            </div>
            <div class="bubble typing-indicator">
                <div class="dot"></div>
                <div class="dot"></div>
                <div class="dot"></div>
            </div>
        `;
        chatbox.appendChild(msgDiv);
        scrollToBottom();
    }

    function removeTypingIndicator() {
        const loader = document.getElementById('typingIndicator');
        if (loader) loader.remove();
    }

    function scrollToBottom() {
        // smooth scroll
        chatbox.scrollTo({
            top: chatbox.scrollHeight,
            behavior: 'smooth'
        });
    }

    function escapeHTML(str) {
        return str.replace(/[&<>'"]/g, 
            tag => ({
                '&': '&amp;',
                '<': '&lt;',
                '>': '&gt;',
                "'": '&#39;',
                '"': '&quot;'
            }[tag] || tag)
        );
    }
});
