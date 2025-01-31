document.addEventListener('DOMContentLoaded', () => {
    const video = document.getElementById('videoElement');
    const translationText = document.getElementById('translationText');
    const statusElement = document.getElementById('status');
    const translationStatus = document.getElementById('translationStatus');
    const startBtn = document.getElementById('startBtn');
    const stopBtn = document.getElementById('stopBtn');
    const recordingDot = document.querySelector('.recording-dot');
    let stream = null;
    let isTranslating = false;
    let translationInterval = null;

    async function startVideo() {
        try {
            stream = await navigator.mediaDevices.getUserMedia({ 
                video: {
                    width: 1280,
                    height: 720
                }
            });
            video.srcObject = stream;
            statusElement.textContent = 'Camera is ready';
            startBtn.style.display = 'none';
            stopBtn.style.display = 'block';
            
            // Update translation status
            translationStatus.textContent = 'Translation Active';
            recordingDot.style.animation = 'pulse 1.5s infinite';
        } catch (err) {
            console.error('Error accessing camera:', err);
            statusElement.textContent = 'Error accessing camera. Please make sure camera permissions are granted.';
        }
    }

    function stopVideo() {
        if (stream) {
            stream.getTracks().forEach(track => track.stop());
            video.srcObject = null;
            stream = null;
        }
        if (translationInterval) {
            clearInterval(translationInterval);
            translationInterval = null;
        }
        isTranslating = false;
        startBtn.style.display = 'block';
        stopBtn.style.display = 'none';
        statusElement.textContent = 'Translation stopped';
        translationText.textContent = 'Waiting for sign language gestures...';
        
        // Update translation status
        translationStatus.textContent = 'Translation Paused';
        recordingDot.style.animation = 'none';
    }

    function startSignDetection() {
        if (!isTranslating && stream) {
            isTranslating = true;
            const canvas = document.createElement('canvas');
            const context = canvas.getContext('2d');
            canvas.width = 1280;
            canvas.height = 720;

            translationInterval = setInterval(() => {
                context.drawImage(video, 0, 0, canvas.width, canvas.height);
                const imageData = canvas.toDataURL('image/jpeg');
                
                fetch('/detect', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ image: imageData })
                })
                .then(response => response.json())
                .then(data => {
                    if (data.translation && data.translation !== 'No hand gestures detected') {
                        translationText.textContent = data.translation;
                        statusElement.textContent = 'Translation active';
                    }
                })
                .catch(error => {
                    console.error('Error:', error);
                    statusElement.textContent = 'Error processing sign language';
                });
            }, 1000);
        }
    }

    // Event Listeners
    startBtn.addEventListener('click', () => {
        startVideo().then(() => {
            startSignDetection();
        });
    });

    stopBtn.addEventListener('click', stopVideo);

    // Initialize
    stopBtn.style.display = 'none';
    startVideo().then(() => {
        startSignDetection();
    });
});
