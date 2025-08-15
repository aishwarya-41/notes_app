from flask import request, jsonify, Blueprint, render_template, url_for, redirect
from . import db
from .models import Notes

views = Blueprint('views',__name__)

@views.route('/')
def index():
    notes = Notes.query.all()
    return render_template('index.html',notes=notes)

@views.route('/add',methods=['POST'])
def add_note():
    reason = request.form.get('i1')
    description = request.form.get('t1')

    if not reason.strip() or not description.strip():
       notes = Notes.query.all()
       return render_template('index.html', notes=notes)
    
    new_note = Notes(reason=reason, description=description)

    db.session.add(new_note)
    db.session.commit()

    return redirect(url_for('views.index'))
    

@views.route('/delete/<int:note_id>',methods=['POST'])
def delete_note(note_id):
    note = Notes.query.get_or_404(note_id) 
    db.session.delete(note)
    db.session.commit()
    
    return redirect(url_for('views.index'))