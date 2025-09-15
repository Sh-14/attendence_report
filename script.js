// Register Service Worker
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('ServiceWorker registration successful with scope: ', registration.scope);
            })
            .catch(error => {
                console.log('ServiceWorker registration failed: ', error);
            });
    });
}

document.addEventListener('DOMContentLoaded', () => {
    const chatBox = document.getElementById('chat-box');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');

    let onlineDb = null;
    let offlineDb = null;

    // Fetch knowledge bases
    fetch('online_db.json')
        .then(response => response.json())
        .then(data => {
            onlineDb = data.physio;
        })
        .catch(error => {
            console.error('Error fetching online DB:', error);
        });

    fetch('offline_db.json')
        .then(response => response.json())
        .then(data => {
            offlineDb = data.physio;
        })
        .catch(error => {
            console.error('Error fetching offline DB:', error);
        });


    sendBtn.addEventListener('click', sendMessage);
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });

    function sendMessage() {
        const userMessage = userInput.value.trim();
        if (userMessage === '') return;

        addMessage(userMessage, 'user');
        userInput.value = '';

        setTimeout(() => {
            getBotResponse(userMessage);
        }, 500);
    }

    function addMessage(message, sender) {
        const messageElement = document.createElement('div');
        messageElement.classList.add('message', sender === 'user' ? 'user-message' : 'bot-message');

        const p = document.createElement('p');
        p.innerHTML = message; // Use innerHTML to allow for formatted responses
        messageElement.appendChild(p);

        chatBox.appendChild(messageElement);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function getBotResponse(userMessage) {
        const lowerCaseMessage = userMessage.toLowerCase();
        let diagnosis = null;

        if (navigator.onLine && onlineDb) {
            diagnosis = findDiagnosis(lowerCaseMessage, onlineDb);
        }

        if (!diagnosis && offlineDb) {
            diagnosis = findDiagnosis(lowerCaseMessage, offlineDb);
        }

        if (diagnosis) {
            const response = `<strong>Symptoms:</strong> ${diagnosis.symptoms}<br><br><strong>Possible Diagnosis:</strong> ${diagnosis.diagnosis}`;
            addMessage(response, 'bot');
        } else {
            addMessage("I'm sorry, I can't seem to find a diagnosis for your symptoms. It's always best to consult with a qualified physiotherapist for an accurate assessment.", 'bot');
        }
    }

    function findDiagnosis(message, db) {
        for (const item of db) {
            for (const keyword of item.keywords) {
                if (message.includes(keyword)) {
                    return item;
                }
            }
        }
        return null;
    }
});
