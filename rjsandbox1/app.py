import os
import uuid

from flask import Flask, render_template, request, redirect, url_for, current_app, abort
from werkzeug.utils import secure_filename

from db import get_db, init_app


ALLOWED_IMAGE_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp', 'gif'}


def allowed_image(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_IMAGE_EXTENSIONS


def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY='dev',
        DATABASE=os.path.join(app.instance_path, 'cookies.db'),
        SCHEMA_PATH='schema_new.sql',
        UPLOAD_FOLDER=os.path.join(app.static_folder, 'images', 'uploads')
    )

    os.makedirs(app.instance_path, exist_ok=True)
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

    init_app(app)

    register_routes(app)

    return app


def register_routes(app):
    @app.route('/')
    def index():
        db = get_db()
        rows = db.execute(
            'SELECT id, name, cookie_type, short_description AS description, image_path FROM cookies ORDER BY name'
        ).fetchall()
        cookies = [dict(row) for row in rows]
        return render_template('index.html', cookies=cookies, active_page='home')

    @app.route('/cookie/<int:cookie_id>')
    def cookie_detail(cookie_id):
        db = get_db()
        cookie_row = db.execute('SELECT * FROM cookies WHERE id = ?', (cookie_id,)).fetchone()

        if cookie_row is None:
            return "Cookie recipe not found", 404

        cookie = dict(cookie_row)
        ingredients = [line.strip() for line in (cookie.get('ingredients_text') or '').splitlines() if line.strip()]
        directions = [line.strip() for line in (cookie.get('directions_text') or '').splitlines() if line.strip()]

        cookie_context = {
            'id': cookie['id'],
            'name': cookie['name'],
            'cookie_type': cookie['cookie_type'],
            'long_description': cookie.get('long_description') or cookie.get('short_description'),
            'image_path': cookie.get('image_path') or 'images/about.webp',
            'image_alt': cookie.get('image_alt') or f"{cookie['name']} cookie recipe",
            'ingredients': ingredients,
            'directions': directions,
            'prep_time': cookie.get('prep_time'),
            'cook_time': cookie.get('cook_time'),
            'difficulty': cookie.get('difficulty'),
            'yield_amount': cookie.get('yield_amount'),
            'dietary_info': cookie.get('dietary_info'),
            'storage_instructions': cookie.get('storage_instructions')
        }

        return render_template('cookie_detail.html', cookie=cookie_context, active_page='cookie_detail')

    @app.route('/add-cookie', methods=['GET', 'POST'])
    def add_cookie():
        error = None
        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            cookie_type = request.form.get('cookie_type', '').strip()
            short_description = request.form.get('short_description', '').strip()
            long_description = request.form.get('long_description', '').strip()
            ingredients_text = request.form.get('ingredients', '')
            directions_text = request.form.get('directions', '')
            prep_time = request.form.get('prep_time', '').strip() or None
            cook_time = request.form.get('cook_time', '').strip() or None
            difficulty = request.form.get('difficulty', '').strip() or 'Medium'
            yield_amount = request.form.get('yield_amount', '').strip() or None
            dietary_info = request.form.get('dietary_info', '').strip() or None
            storage_instructions = request.form.get('storage_instructions', '').strip() or None
            image_file = request.files.get('image-upload')

            image_path = 'images/about.webp'
            image_alt = f'{name} cookie recipe'

            if image_file and image_file.filename:
                filename = secure_filename(image_file.filename)
                if not allowed_image(filename):
                    error = 'Please upload an image in PNG, JPG, JPEG, WEBP, or GIF format.'
                else:
                    name_root, ext = os.path.splitext(filename)
                    unique_name = f"{name_root}_{uuid.uuid4().hex[:8]}{ext.lower()}"
                    upload_folder = current_app.config['UPLOAD_FOLDER']
                    os.makedirs(upload_folder, exist_ok=True)
                    save_path = os.path.join(upload_folder, unique_name)
                    image_file.save(save_path)
                    image_path = '/'.join(['images', 'uploads', unique_name])
                    image_alt = name or filename

            if not (name and short_description and ingredients_text.strip() and directions_text.strip()):
                error = 'Please complete all required fields before submitting.'
            else:
                if error is None:
                    db = get_db()
                    cursor = db.execute(
                        '''
                        INSERT INTO cookies (
                            name, cookie_type, short_description, long_description,
                            ingredients_text, directions_text, prep_time, cook_time, difficulty,
                            yield_amount, dietary_info, storage_instructions, image_path, image_alt
                        )
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                        ''',
                        (
                            name,
                            cookie_type,
                            short_description,
                            long_description,
                            ingredients_text,
                            directions_text,
                            prep_time,
                            cook_time,
                            difficulty,
                            yield_amount,
                            dietary_info,
                            storage_instructions,
                            image_path,
                            image_alt
                        )
                    )
                    db.commit()
                    new_id = cursor.lastrowid
                    return redirect(url_for('cookie_detail', cookie_id=new_id))

        return render_template('add_cookie.html', active_page='add_cookie', error=error)

    @app.route('/cookie/<int:cookie_id>/delete', methods=['POST'])
    def delete_cookie(cookie_id):
        db = get_db()
        # Get image path before deleting
        image_path = db.execute('SELECT image_path FROM cookies WHERE id = ?', (cookie_id,)).fetchone()
        
        # Delete the cookie recipe
        db.execute('DELETE FROM cookies WHERE id = ?', (cookie_id,))
        db.commit()
        
        # Delete the associated image if it exists and it's not the default image
        if image_path and image_path['image_path'] and not image_path['image_path'].endswith('about.webp'):
            try:
                os.remove(os.path.join(current_app.static_folder, image_path['image_path'].lstrip('/')))
            except OSError:
                pass  # File doesn't exist or couldn't be deleted
        
        return redirect(url_for('index'))

    @app.route('/cookie/<int:cookie_id>/edit', methods=['GET', 'POST'])
    def edit_cookie(cookie_id):
        db = get_db()
        cookie_row = db.execute('SELECT * FROM cookies WHERE id = ?', (cookie_id,)).fetchone()

        if cookie_row is None:
            abort(404)

        cookie = dict(cookie_row)
        error = None

        if request.method == 'POST':
            name = request.form.get('name', '').strip()
            cookie_type = request.form.get('cookie_type', '').strip()
            short_description = request.form.get('short_description', '').strip()
            long_description = request.form.get('long_description', '').strip()
            ingredients_text = request.form.get('ingredients', '')
            directions_text = request.form.get('directions', '')
            prep_time_input = request.form.get('prep_time')
            cook_time_input = request.form.get('cook_time')
            difficulty_input = request.form.get('difficulty')
            yield_amount_input = request.form.get('yield_amount')
            dietary_info_input = request.form.get('dietary_info')
            storage_instructions_input = request.form.get('storage_instructions')

            prep_time = (prep_time_input or '').strip() or None
            cook_time = (cook_time_input or '').strip() or None
            difficulty = (difficulty_input or '').strip() or cookie.get('difficulty') or 'Unrated'
            yield_amount = (yield_amount_input or '').strip() or None
            dietary_info = (dietary_info_input or '').strip() or None
            storage_instructions = (storage_instructions_input or '').strip() or None
            image_file = request.files.get('image-upload')

            image_path = cookie.get('image_path') or 'images/about.webp'
            image_alt = cookie.get('image_alt') or f"{cookie.get('name', 'Cookie')} recipe"

            if image_file and image_file.filename:
                filename = secure_filename(image_file.filename)
                if not allowed_image(filename):
                    error = 'Please upload an image in PNG, JPG, JPEG, WEBP, or GIF format.'
                else:
                    name_root, ext = os.path.splitext(filename)
                    unique_name = f"{name_root}_{uuid.uuid4().hex[:8]}{ext.lower()}"
                    upload_folder = current_app.config['UPLOAD_FOLDER']
                    os.makedirs(upload_folder, exist_ok=True)
                    save_path = os.path.join(upload_folder, unique_name)
                    image_file.save(save_path)
                    image_path = '/'.join(['images', 'uploads', unique_name])
                    image_alt = name or filename

            if not (name and short_description.strip() and ingredients_text.strip() and directions_text.strip()) and error is None:
                error = 'Please complete all required fields before submitting.'

            if error is None:
                db.execute(
                    '''
                    UPDATE cookies
                    SET name = ?, cookie_type = ?, short_description = ?, long_description = ?,
                        ingredients_text = ?, directions_text = ?, image_path = ?, image_alt = ?,
                        prep_time = ?, cook_time = ?, difficulty = ?,
                        yield_amount = ?, dietary_info = ?, storage_instructions = ?
                    WHERE id = ?
                    ''',
                    (
                        name,
                        cookie_type,
                        short_description,
                        long_description or short_description,
                        ingredients_text,
                        directions_text,
                        image_path,
                        image_alt,
                        prep_time,
                        cook_time,
                        difficulty,
                        yield_amount,
                        dietary_info,
                        storage_instructions,
                        cookie_id
                    )
                )
                db.commit()
                return redirect(url_for('cookie_detail', cookie_id=cookie_id))

            cookie.update({
                'name': name,
                'cookie_type': cookie_type,
                'short_description': short_description,
                'long_description': long_description or short_description,
                'ingredients_text': ingredients_text,
                'directions_text': directions_text,
                'image_path': image_path,
                'image_alt': image_alt,
                'prep_time': prep_time,
                'cook_time': cook_time,
                'difficulty': difficulty,
                'yield_amount': yield_amount,
                'dietary_info': dietary_info,
                'storage_instructions': storage_instructions
            })

        return render_template('edit_cookie.html', cookie=cookie, error=error, active_page='edit_cookie')


    @app.route('/about')
    def about():
        return render_template('about.html', active_page='about')

    @app.route('/contact')
    def contact():
        return render_template('contact.html', active_page='contact')


app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
