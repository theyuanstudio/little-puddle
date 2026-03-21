/*  Little Puddle — Shared Game UI helpers
 *  Provides consistent icon rendering and utility functions.
 */
const PuddleUI = (() => {
    const SPEAKER_ICON = 'assets/icons/speaker.png';

    // Returns HTML for the speaker icon at the given size
    function speakerImg(size) {
        size = size || 24;
        return '<img src="' + SPEAKER_ICON + '" alt="Audio" style="width:' + size + 'px;height:' + size + 'px;vertical-align:middle">';
    }

    // Returns HTML for the audio toggle button
    function audioToggleHTML(onclick) {
        return '<button class="audio-toggle" id="audio-toggle" onclick="' + (onclick || 'PuddleUI.toggleAudio()') + '">' + speakerImg(24) + '</button>';
    }

    // Toggle audio and update button appearance
    function toggleAudio() {
        SproutAudio.toggle();
        updateAudioButton();
    }

    // Update audio toggle button to reflect current state
    function updateAudioButton(btnId) {
        const b = document.getElementById(btnId || 'audio-toggle');
        if (!b) return;
        b.innerHTML = speakerImg(24);
        b.classList.toggle('off', !SproutAudio.enabled);
    }

    // Spawn celebration particles inside a container
    function spawnParticles(container, emojis, count) {
        container = container || document.querySelector('.game-container') || document.getElementById('game-container') || document.getElementById('game');
        emojis = emojis || ['⭐', '🌟', '✨', '🎉', '💫'];
        count = count || 6;
        for (let i = 0; i < count; i++) {
            const p = document.createElement('div');
            p.className = 'particle';
            p.textContent = emojis[Math.floor(Math.random() * emojis.length)];
            p.style.left = (30 + Math.random() * 40) + '%';
            p.style.top = (30 + Math.random() * 30) + '%';
            p.style.setProperty('--dx', (Math.random() - 0.5) * 200 + 'px');
            p.style.setProperty('--dy', -(50 + Math.random() * 150) + 'px');
            container.appendChild(p);
            setTimeout(() => p.remove(), 1000);
        }
    }

    // Auto-init: sync audio button on load
    document.addEventListener('DOMContentLoaded', () => {
        updateAudioButton();
    });

    return { speakerImg, audioToggleHTML, toggleAudio, updateAudioButton, spawnParticles };
})();
