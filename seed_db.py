from app import create_app
from models import db, User, Member, Activity, Letter

app = create_app()

with app.app_context():
    db.create_all()
    # bikin user admin default
    if not User.query.filter_by(username='admin').first():
        u = User(username='admin', is_admin=True)
        u.set_password('admin123')  # ganti password setelah
        db.session.add(u)
    # contoh anggota
    if Member.query.count() == 0:
        db.session.add(Member(name='Andi Setiawan', nis='12345', grade='XI-IPA', role='Ketua', phone='081234567890'))
        db.session.add(Member(name='Budi Santoso', nis='12346', grade='XI-IPS', role='Sekretaris', phone='081298765432'))
    # contoh kegiatan
    if Activity.query.count() == 0:
        db.session.add(Activity(title='Rapat OSIS', description='Rapat koordinasi pengurus', date=None, location='Ruang OSIS'))
    # contoh surat
    if Letter.query.count() == 0:
        db.session.add(Letter(letter_no='001/OSIS/2025', subject='Surat Undangan Rapat', type='masuk', date=None, notes='-'))
    db.session.commit()
    print('Database di-seed.')
