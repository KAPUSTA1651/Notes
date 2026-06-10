document.getElementById('taskForm').addEventListener('submit', function(event) {
    event.preventDefault();

    const title = document.getElementById('title').value;
    const description = document.getElementById('description').value;

    const data = {
        title: title,
        description: description,
        created_at: new Date().toISOString(),
        status: false 
    };

    fetch('/tasks', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById('resultMessage').innerText = 'Задача успешно добавлена!';
        document.getElementById('taskForm').reset(); 
    })
    .catch(error => {
        console.error('Ошибка:', error);
        document.getElementById('resultMessage').innerText = 'Не удалось добавить задачу.';
    });
});