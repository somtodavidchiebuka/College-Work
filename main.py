from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def index_p():
    person = 'Bob'
    action = 'dancing'
    gift = 'roses'
    noun = 'person'
    regards = 'Kind Regards'
    author = 'Somto Chiebuka'
    return render_template('index.html',
                           name=person, verb=action,
                           gift=gift, noun=noun,
                           closing_word=regards, author=author)

@app.route('/newpage')
def newpag():
    person = 'Bob'
    action = 'dancing'
    gift = 'roses'
    noun = 'person'
    regards = 'Warm Regards'
    author = 'Somto Chiebuka'
    return render_template('newpage.html',
                           name=person, verb=action,
                           gift=gift, noun=noun,
                           closing_word=regards, author=author)


if __name__ == '__main__':
    app.run(debug=True)
