from flask import Flask, render_template, request, redirect

app = Flask(__name__)

tasks = []

@app.route('/')
def index():
    total = len(tasks)
    completed = sum(1 for task in tasks if task['done'])
    incomplete = total - completed

    return render_template(
        'index.html',
        tasks=tasks,
        total=total,
        completed=completed,
        incomplete=incomplete
    )

@app.route('/add', methods=['POST'])
def add():
    task_name = request.form.get('task')
    if task_name:
        tasks.append({'name': task_name, 'done': False})
    return redirect('/')

@app.route('/complete/<int:index>')
def complete(index):
    if 0 <= index < len(tasks):
        tasks[index]['done'] = True
    return redirect('/')

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)