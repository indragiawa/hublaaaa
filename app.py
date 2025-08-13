from flask import Flask, render_template, redirect, url_for, flash, request, session
from config import Config
from models import db, User, Member, Activity, Letter
from forms import LoginForm, MemberForm, ActivityForm, LetterForm
import os

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # ensure instance folder exists
    os.makedirs(os.path.join(os.path.dirname(__file__), 'instance'), exist_ok=True)

    db.init_app(app)

    with app.app_context():
        db.create_all()

    # simple login_required decorator
    from functools import wraps
    def login_required(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Silakan login terlebih dahulu.', 'warning')
                return redirect(url_for('login', next=request.path))
            return f(*args, **kwargs)
        return decorated_function

    @app.route('/')
    def index():
        if 'user_id' in session:
            return redirect(url_for('dashboard'))
        return redirect(url_for('login'))

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            if user and user.check_password(form.password.data):
                session['user_id'] = user.id
                session['username'] = user.username
                flash('Login berhasil.', 'success')
                next_page = request.args.get('next') or url_for('dashboard')
                return redirect(next_page)
            flash('Username atau password salah.', 'danger')
        return render_template('login.html', form=form)

    @app.route('/logout')
    def logout():
        session.clear()
        flash('Anda telah logout.', 'info')
        return redirect(url_for('login'))

    @app.route('/dashboard')
    @login_required
    def dashboard():
        members_count = Member.query.count()
        activities_count = Activity.query.count()
        letters_count = Letter.query.count()
        return render_template('dashboard.html',
                               members_count=members_count,
                               activities_count=activities_count,
                               letters_count=letters_count)

    # ---------- Members CRUD ----------
    @app.route('/members')
    @login_required
    def members():
        all_members = Member.query.order_by(Member.created_at.desc()).all()
        return render_template('members.html', members=all_members)

    @app.route('/members/add', methods=['GET','POST'])
    @login_required
    def add_member():
        form = MemberForm()
        if form.validate_on_submit():
            m = Member(
                name=form.name.data,
                nis=form.nis.data,
                grade=form.grade.data,
                role=form.role.data,
                phone=form.phone.data
            )
            db.session.add(m)
            db.session.commit()
            flash('Anggota berhasil ditambahkan.', 'success')
            return redirect(url_for('members'))
        return render_template('member_form.html', form=form, action='Tambah')

    @app.route('/members/edit/<int:id>', methods=['GET','POST'])
    @login_required
    def edit_member(id):
        m = Member.query.get_or_404(id)
        form = MemberForm(obj=m)
        if form.validate_on_submit():
            form.populate_obj(m)
            db.session.commit()
            flash('Anggota berhasil diperbarui.', 'success')
            return redirect(url_for('members'))
        return render_template('member_form.html', form=form, action='Ubah')

    @app.route('/members/delete/<int:id>', methods=['POST'])
    @login_required
    def delete_member(id):
        m = Member.query.get_or_404(id)
        db.session.delete(m)
        db.session.commit()
        flash('Anggota berhasil dihapus.', 'success')
        return redirect(url_for('members'))

    # ---------- Activities CRUD ----------
    @app.route('/activities')
    @login_required
    def activities():
        all_acts = Activity.query.order_by(Activity.date.desc().nullslast()).all()
        return render_template('activities.html', activities=all_acts)

    @app.route('/activities/add', methods=['GET','POST'])
    @login_required
    def add_activity():
        form = ActivityForm()
        if form.validate_on_submit():
            a = Activity(
                title=form.title.data,
                description=form.description.data,
                date=form.date.data,
                location=form.location.data
            )
            db.session.add(a)
            db.session.commit()
            flash('Kegiatan berhasil ditambahkan.', 'success')
            return redirect(url_for('activities'))
        return render_template('activity_form.html', form=form, action='Tambah')

    @app.route('/activities/edit/<int:id>', methods=['GET','POST'])
    @login_required
    def edit_activity(id):
        a = Activity.query.get_or_404(id)
        form = ActivityForm(obj=a)
        if form.validate_on_submit():
            form.populate_obj(a)
            db.session.commit()
            flash('Kegiatan berhasil diperbarui.', 'success')
            return redirect(url_for('activities'))
        return render_template('activity_form.html', form=form, action='Ubah')

    @app.route('/activities/delete/<int:id>', methods=['POST'])
    @login_required
    def delete_activity(id):
        a = Activity.query.get_or_404(id)
        db.session.delete(a)
        db.session.commit()
        flash('Kegiatan berhasil dihapus.', 'success')
        return redirect(url_for('activities'))

    # ---------- Letters CRUD ----------
    @app.route('/letters')
    @login_required
    def letters():
        all_letters = Letter.query.order_by(Letter.date.desc().nullslast()).all()
        return render_template('letters.html', letters=all_letters)

    @app.route('/letters/add', methods=['GET','POST'])
    @login_required
    def add_letter():
        form = LetterForm()
        if form.validate_on_submit():
            l = Letter(
                letter_no=form.letter_no.data,
                subject=form.subject.data,
                type=form.type.data,
                date=form.date.data,
                notes=form.notes.data
            )
            db.session.add(l)
            db.session.commit()
            flash('Surat berhasil ditambahkan.', 'success')
            return redirect(url_for('letters'))
        return render_template('letter_form.html', form=form, action='Tambah')

    @app.route('/letters/edit/<int:id>', methods=['GET','POST'])
    @login_required
    def edit_letter(id):
        l = Letter.query.get_or_404(id)
        form = LetterForm(obj=l)
        if form.validate_on_submit():
            form.populate_obj(l)
            db.session.commit()
            flash('Surat berhasil diperbarui.', 'success')
            return redirect(url_for('letters'))
        return render_template('letter_form.html', form=form, action='Ubah')

    @app.route('/letters/delete/<int:id>', methods=['POST'])
    @login_required
    def delete_letter(id):
        l = Letter.query.get_or_404(id)
        db.session.delete(l)
        db.session.commit()
        flash('Surat berhasil dihapus.', 'success')
        return redirect(url_for('letters'))

    # context processor buat akses username
    @app.context_processor
    def inject_user():
        return dict(logged_in = ('user_id' in session),
                    username = session.get('username'))

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)

