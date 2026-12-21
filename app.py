from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route('/')
def index():
    # Renders the main game page
    return render_template('index.html')

@app.route('/play', methods=['POST'])
def play():
    data = request.json
    try:
        # Extract and validate user input based on original game rules
        target_multiplier = float(data.get('target_multiplier'))
        bet_amount = float(data.get('bet_amount'))
        
        if target_multiplier < 1.01 or target_multiplier > 1000000.01:
            return jsonify({'error': 'Multiplier must be within range'}), 400
        if bet_amount < 5:
            return jsonify({'error': 'Minimum bet is $5'}), 400
        


        #////////////////////////////////////////////////////
        
        # Generate the casino result
        casino_result = random.triangular(0, 1, 0.01)
        
        # Subtracts the deciaml from casino_result from 1
        denominator = 1 - casino_result

        #Multiplier turns into a decimal
        multiplier = 99 / denominator

        #result of multiplier is put into raw_score
        raw_score = multiplier / 100

        #Guarantee score AT LEAST 1.00x
        score = max(1.00, raw_score)

        #////////////////////////////////////////////////////



        # Original logic: Multiplier Has To Equal Casino or Higher
        win = target_multiplier <= score
        
        response = {
            'casino_result': round((score), 2),
            'win': win,
            'bet_amount': bet_amount,
            'winning': round((bet_amount * score), 2) if win else 0,
            'total_cashout': round(((bet_amount * raw_score) + bet_amount), 2) if win else 0
        }
        return jsonify(response)
        
    except ValueError:
        return jsonify({'error': 'Invalid input. Numbers only.'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
