document.getElementById('generateForm').addEventListener('submit', async function(e) {
    e.preventDefault();

    const product_name = document.getElementById('product_name').value;
    const product_desc = document.getElementById('product_desc').value;
    const btn = document.getElementById('generateBtn');
    const btnText = document.getElementById('btnText');
    const loader = document.getElementById('loader');
    const results = document.getElementById('results');

    // UI Loading State
    btn.disabled = true;
    btnText.textContent = "Generating Magic...";
    loader.classList.remove('hidden');
    results.classList.add('hidden');

    try {
        const response = await fetch('/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ product_name, product_desc }),
        });

        const data = await response.json();

        if (data.error) {
            alert("Error: " + data.error);
            return;
        }

        // Render Stories
        const storiesContainer = document.getElementById('stories-container');
        storiesContainer.innerHTML = '';
        data.stories.forEach((story, index) => {
            const card = document.createElement('div');
            card.className = 'card';
            card.innerHTML = `<strong>Story #${index + 1}</strong><br><br>${story}`;
            storiesContainer.appendChild(card);
        });

        // Render Copies
        const copiesContainer = document.getElementById('copies-container');
        copiesContainer.innerHTML = '';
        data.copies.forEach((copy, index) => {
            const card = document.createElement('div');
            card.className = 'card';
            card.innerHTML = `<strong>Copy #${index + 1}</strong><br><br>${copy}`;
            copiesContainer.appendChild(card);
        });

        // Render Video
        const videoContainer = document.getElementById('video-container');
        videoContainer.innerHTML = '';
        if (data.video_url) {
            const video = document.createElement('video');
            video.src = data.video_url;
            video.controls = true;
            videoContainer.appendChild(video);
        } else {
            videoContainer.innerHTML = '<div style="color:white; padding: 20px; text-align: center;">Video generation failed or timed out.</div>';
        }

        results.classList.remove('hidden');

    } catch (error) {
        console.error('Error:', error);
        alert('An error occurred while generating the ads.');
    } finally {
        btn.disabled = false;
        btnText.textContent = "✨ Generate Ads";
        loader.classList.add('hidden');
    }
});
