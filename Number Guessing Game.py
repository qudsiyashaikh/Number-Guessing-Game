import random
from flask import Flask, render_template_string, request, session

app = Flask(__name__)
# A secret key is required to keep session data secure
app.secret_key = 'super_secret_game_key'

# --- HTML & CSS TEMPLATE ---
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Number Guessing Game</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f4f9;
            text-align: center;
            margin-top: 50px;
        }
        .container {
            display: inline-block;
            padding: 30px;
            background: white;
            border-radius: 10px;
            box-shadow: 0px 0px 15px rgba(0,0,0,0.1);
            width: 400px;
        }
        h2 { color: #333; }
        p { color: #666; font-size: 15px; }
        input[type="number"] {
            width: 80%;
            padding: 10px;
            margin: 15px 0;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-size: 16px;
            text-align: center;
        }
        button {
            width: 84%;
            color: white;
            border: none;
            padding: 12px;
            font-size: 16px;
            font-weight: bold;
            border-radius: 5px;
            cursor: pointer;
        }
        .btn-guess { background-color: #007BFF; }
        .btn-guess:hover { background-color: #0056b3; }
        .btn-reset { background-color: #dc3545; margin-top: 10px; }
        .btn-reset:hover { background-color: #bd2130; }
        
        .message {
            margin-top: 20px;
            padding: 12px;
            border-radius: 5px;
            font-weight: bold;
            font-size: 18px;
        }
        .hint-high { background-color: #fff3cd; color: #856404; }
        .hint-low { background-color: #cce5ff; color: #004085; }
        .success { background-color: #d4edda; color: #155724; }
        .attempts { margin-top: 10px; color: #555; font-weight: bold; }
    </style>
</head>
<body>

<div class="container">
    <h2>🎯 Number Guessing Game</h2>
    <p>I have thought of a number between 1 and 100. Can you guess it?</p>
    
    <!-- Game Form -->
    <form method="POST">
        {% if not game_over %}
            <input type="number" name="user_guess" min="1" max="100" placeholder="Enter your guess (1-100)" required autofocus>
            <button type="submit" name="action" value="guess" class="btn-guess">Guess Now!</button>
        {% endif %}
        
        <button type="submit" name="action" value="reset" class="btn-reset" formnovalidate>Restart Game</button>
    </form>

    <!-- Displaying messages on the UI based on conditions -->
    {% if message %}
        <div class="message {{ msg_class }}">
            {{ message }}
        </div>
    {% endif %}

    {% if attempts > 0 %}
        <div class="attempts">Total Attempts: {{ attempts }}</div>
    {% endif %}
</div>

</body>
</html>
"""

# --- GAME LOGIC ROUTE ---
@app.route('/', methods=['GET', 'POST'])
def play_game():
    # If the game is opened for the first time or reset, generate a new random number
    if 'secret_number' not in session:
        session['secret_number'] = random.randint(1, 100)  # Random Module Concept
        session['attempts'] = 0
        session['game_over'] = False

    message = ""
    msg_class = ""
    
    if request.method == 'POST':
        action = request.form.get('action')
        
        # If the user clicked the reset button
        if action == 'reset':
            session.pop('secret_number', None) # Delete the old number to allow a new one to be generated
            return render_template_string(HTML, message="A new game has started!", msg_class="hint-low", attempts=0, game_over=False)

        # If the user submitted a guessed number
        if action == 'guess' and not session['game_over']:
            user_guess = int(request.form.get('user_guess'))
            session['attempts'] += 1
            secret = session['secret_number']
            
            # --- CONDITIONS SECTION (Hint High/Low Logic) ---
            if user_guess == secret:
                message = f"🎉 Congratulations! You guessed the correct number in {session['attempts']} attempts!"
                msg_class = "success"
                session['game_over'] = True
            elif user_guess > secret:
                message = "📉 Too High! Try guessing a smaller number."
                msg_class = "hint-high"
            else:
                message = "📈 Too Low! Try guessing a larger number."
                msg_class = "hint-low"

    return render_template_string(
        HTML, 
        message=message, 
        msg_class=msg_class, 
        attempts=session.get('attempts', 0),
        game_over=session.get('game_over', False)
    )

if __name__ == '__main__':
    app.run(debug=True)