from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h1>Главная страница</h1>
    <p>Добро пожаловать на сайт!</p>
    
    <h3>Навигация:</h3>
    <ul>
        <li><a href="/">Главная</a></li>
        <li><a href="/about">О нас</a></li>
        <li><a href="/contact">Контакты</a></li>
        <li><a href="/user/Иван">Пример: Профиль пользователя</a></li>
        <li><a href="/post/5">Пример: Пост №5</a></li>
    </ul>
    '''

@app.route('/about')
def about():
    return '''
    <h1>О нас</h1>
    <p>Это страница с информацией о нашем проекте.</p>
    <p>Мы учимся создавать веб-приложения на Flask!</p>
    
    <br>
    <a href="/">← Вернуться на главную</a>
    '''

@app.route('/contact')
def contact():
    return '''
    <h1>Контакты</h1>
    <p>Email: info@example.com</p>
    <p>Телефон: +7 (123) 456-78-90</p>
    
    <br>
    <a href="/">← Вернуться на главную</a>
    '''

@app.route('/user/<username>')
def show_user(username):
    return f'''
    <h1>Профиль пользователя</h1>
    <p>Привет, <b>{username}</b>! Добро пожаловать на сайт.</p>
    <p>Это твоя персональная страница.</p>
    
    <br>
    <a href="/">← Вернуться на главную</a>
    '''

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'''
    <h1>Пост #{post_id}</h1>
    <p>Это страница поста с ID: {post_id}</p>
    <p>Здесь будет содержание поста...</p>
    
    <br>
    <a href="/">← Вернуться на главную</a>
    <br>
    <a href="/contact">Связаться с нами</a>
    '''

if __name__ == '__main__':
    app.run(debug=True)
    