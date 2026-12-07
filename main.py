from flask import Flask, render_template

app = Flask(__name__)


@app.route('/')
def thanks():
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


if __name__ == '__main__':
    app.run(debug=True)
