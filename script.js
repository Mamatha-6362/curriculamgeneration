async function generateCourse() {
    const topic = document.getElementById('topic').value;
    const level = document.getElementById('level').value;
    const duration = document.getElementById('duration').value;
    const context = document.getElementById('context').value;

    if (!topic) {
        alert("Please enter a topic.");
        return;
    }

    const btn = document.getElementById('generate-btn');
    const loader = document.getElementById('loader');
    const btnText = btn.querySelector('.btn-text');
    const resultsSection = document.getElementById('results-section');

    // Loading state
    btn.disabled = true;
    loader.style.display = 'block';
    btnText.style.opacity = '0';
    resultsSection.classList.add('hidden');

    try {
        const response = await fetch('/api/generate_course', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                topic: topic,
                level: level,
                duration: duration,
                additional_context: context
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.error || 'Failed to generate course');
        }

        const data = await response.json();
        renderCourse(data);

    } catch (error) {
        alert("Error: " + error.message);
        console.error(error);
    } finally {
        // Reset state
        btn.disabled = false;
        loader.style.display = 'none';
        btnText.style.opacity = '1';
    }
}

function renderCourse(data) {
    const resultsSection = document.getElementById('results-section');
    const title = document.getElementById('course-title');
    const desc = document.getElementById('course-description');
    const outcomesList = document.getElementById('outcomes-list');
    const modulesContainer = document.getElementById('modules-container');

    title.textContent = data.title;
    desc.textContent = data.description;

    // Clear previous outcomes
    outcomesList.innerHTML = '';
    if (data.learning_outcomes) {
        data.learning_outcomes.forEach(outcome => {
            const li = document.createElement('li');
            li.textContent = outcome;
            outcomesList.appendChild(li);
        });
    }

    // Clear previous modules
    modulesContainer.innerHTML = '';
    if (data.modules) {
        data.modules.forEach(module => {
            const moduleCard = document.createElement('div');
            moduleCard.className = 'module-card';

            const moduleTitle = document.createElement('h3');
            moduleTitle.className = 'module-title';
            moduleTitle.textContent = module.title;
            moduleCard.appendChild(moduleTitle);

            if (module.topics) {
                module.topics.forEach(topic => {
                    const topicItem = document.createElement('div');
                    topicItem.className = 'topic-item';

                    const topicTitle = document.createElement('div');
                    topicTitle.className = 'topic-title';
                    topicTitle.textContent = topic.title;
                    topicItem.appendChild(topicTitle);

                    const topicMeta = document.createElement('div');
                    topicMeta.className = 'topic-meta';
                    topicMeta.textContent = `${topic.duration} • ${topic.description}`;
                    topicItem.appendChild(topicMeta);

                    moduleCard.appendChild(topicItem);
                });
            }

            modulesContainer.appendChild(moduleCard);
        });
    }

    resultsSection.classList.remove('hidden');
    resultsSection.scrollIntoView({ behavior: 'smooth' });
}
