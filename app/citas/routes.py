from flask import render_template, request, redirect, url_for, Blueprint
from app import db
from app.models import Cita, Medico, Paciente

bp_citas = Blueprint('citas', __name__, template_folder='templates')

@bp_citas.route('/')
def index():
    citas = Cita.query.all()
    return render_template('citas/index.html', citas=citas)

@bp_citas.route('/create', methods=['GET', 'POST'])
def create():
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        fecha = request.form.get('fecha')
        hora = request.form.get('hora')
        medico_id = request.form.get('medico_id')
        paciente_id = request.form.get('paciente_id')
        
        cita = Cita(
            fecha=fecha,
            hora=hora,
            medico_id=medico_id,
            paciente_id=paciente_id
        )
        db.session.add(cita)
        db.session.commit()
        
        return redirect(url_for('citas.index'))
    
    return render_template('citas/create.html', medicos=medicos, pacientes=pacientes)

@bp_citas.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cita = Cita.query.get_or_404(id)
    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    
    if request.method == 'POST':
        cita.fecha = request.form.get('fecha')
        cita.hora = request.form.get('hora')
        cita.medico_id = request.form.get('medico_id')
        cita.paciente_id = request.form.get('paciente_id')
        db.session.commit()
        return redirect(url_for('citas.index'))
    
    return render_template('citas/edit.html', cita=cita, medicos=medicos, pacientes=pacientes)

@bp_citas.route('/delete/<int:id>')
def delete(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()
    return redirect(url_for('citas.index'))