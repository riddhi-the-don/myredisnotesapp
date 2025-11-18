from flask import Flask, render_template, request, redirect, url_for
import redis

# Initialize Flask app and Redis client
app = Flask(__name__)
r = redis.Redis(
    host="redis-16480.c244.us-east-1-2.ec2.cloud.redislabs.com",
    port=16480,
    username="default",
    password="QaTAWAv5fLjsXylWqUCEO8qKGlPnlz84",
    decode_responses=True
)

@app.route('/')
def index():
    # Fetch all notes from Redis
    notes = r.lrange("notes", 0, -1)
    return render_template("index.html", notes=notes)

@app.route('/add', methods=['POST'])
def add_note():
    note = request.form.get('note')
    if note:
        # Store the note in Redis (list)
        r.rpush("notes", note)
    return redirect(url_for('index'))

@app.route('/edit/<int:index>', methods=['GET', 'POST'])
def edit_note(index):
    notes = r.lrange("notes", 0, -1)
    if request.method == 'POST':
        new_note = request.form.get('note')
        if new_note:
            # Update the note in Redis
            r.lset("notes", index, new_note)
            return redirect(url_for('index'))
    # If GET request, show the edit form
    return render_template("edit.html", note=notes[index], index=index)

@app.route('/delete/<int:index>', methods=['POST'])
def delete_note(index):
    notes = r.lrange("notes", 0, -1)
    if 0 <= index < len(notes):
        # Remove the note from the list in Redis
        r.lrem("notes", 0, notes[index])
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
