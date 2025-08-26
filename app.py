from flask import Flask, render_template, request, session, redirect, url_for # type: ignore
import requests # type: ignore

app=Flask(__name__) 
app.secret_key='test_environment'

API_URL = 'https://random-word-api.herokuapp.com/word?number=1'

def get_random_word():
    response= requests.get(API_URL)
    if response.status_code==200:
        return response.json()[0].upper()
    return None

@app.route('/')
def index():
    if 'word' not in session:
        session['word'] = get_random_word()
        session['guesses'] = []
        session['misses'] = 0
        session['message'] =''
    word_display = ''.join({letter if letter in session['guesses'] else '_' for letter in session['word']})
    return render_template('index.html', word_display=word_display, guesses=session['guesses'], misses=session['misses'],message=session.get('message', '') )

@app.route('/reset')
def reset():
    session.pop('word',None)
    session.pop('guesses',None)
    session.pop('misses',None)
    session.pop('message',None)

    return redirect(url_for('index'))

@app.route('/guess', methods=['GET', 'POST'])
def guess():
    guess=request.form['guess'].upper()
    if guess not in session['guesses']:
        session['guesses'].append(guess)
        if guess in session['word']:
            session ['message'] =f"Good Guess! '{guess}' is in the word"
        else:
            session['misses'] += 1
            session['message'] =f"Sorry, '{guess}' is not in the word'"
    else:
        session['misses'] +=1
        session['message'] =f"Sorry, you already guesses '{guess}'."
    return redirect(url_for('index'))

if __name__=='__main__':
    app.run(debug=True)