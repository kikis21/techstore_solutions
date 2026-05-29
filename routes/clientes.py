from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.models import db, Cliente

clientes_bp = Blueprint('clientes', __name__)

@clientes_bp.route('/clientes')
@login_required
def listar_clientes():
    busca = request.args.get('busca')
    if busca:
        clientes = Cliente.query.filter(Cliente.nome.contains(busca) | Cliente.cpf.contains(busca)).all()
    else:
        clientes = Cliente.query.all()
    return render_template('clientes/listar.html', clientes=clientes)

@clientes_bp.route('/clientes/novo', methods=['GET', 'POST'])
@login_required
def novo_cliente():
    if request.method == 'POST':
        nome = request.form.get('nome')
        email = request.form.get('email')
        telefone = request.form.get('telefone')
        cpf = request.form.get('cpf')
        
        novo = Cliente(nome=nome, email=email, telefone=telefone, cpf=cpf)
        db.session.add(novo)
        db.session.commit()
        
        flash('Cliente cadastrado com sucesso!', 'success')
        return redirect(url_for('clientes.listar_clientes'))
        
    return render_template('clientes/form.html', titulo="Novo Cliente")

@clientes_bp.route('/clientes/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    
    if request.method == 'POST':
        cliente.nome = request.form.get('nome')
        cliente.email = request.form.get('email')
        cliente.telefone = request.form.get('telefone')
        cliente.cpf = request.form.get('cpf')
        
        db.session.commit()
        flash('Cliente atualizado!', 'success')
        return redirect(url_for('clientes.listar_clientes'))
        
    return render_template('clientes/form.html', titulo="Editar Cliente", cliente=cliente)

@clientes_bp.route('/clientes/excluir/<int:id>')
@login_required
def excluir_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente excluído!', 'danger')
    return redirect(url_for('clientes.listar_clientes'))
