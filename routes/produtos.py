from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.models import db, Produto

produtos_bp = Blueprint('produtos', __name__)

@produtos_bp.route('/produtos')
@login_required
def listar_produtos():
    produtos = Produto.query.all()
    return render_template('produtos/listar.html', produtos=produtos)

@produtos_bp.route('/produtos/novo', methods=['GET', 'POST'])
@login_required
def novo_produto():
    if request.method == 'POST':
        nome = request.form.get('nome')
        categoria = request.form.get('categoria')
        preco = float(request.form.get('preco'))
        estoque = int(request.form.get('estoque'))
        
        novo = Produto(nome=nome, categoria=categoria, preco=preco, estoque=estoque)
        db.session.add(novo)
        db.session.commit()
        
        flash('Produto cadastrado com sucesso!', 'success')
        return redirect(url_for('produtos.listar_produtos'))
        
    return render_template('produtos/form.html', titulo="Novo Produto")

@produtos_bp.route('/produtos/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_produto(id):
    produto = Produto.query.get_or_404(id)
    
    if request.method == 'POST':
        produto.nome = request.form.get('nome')
        produto.categoria = request.form.get('categoria')
        produto.preco = float(request.form.get('preco'))
        produto.estoque = int(request.form.get('estoque'))
        
        db.session.commit()
        flash('Produto atualizado!', 'success')
        return redirect(url_for('produtos.listar_produtos'))
        
    return render_template('produtos/form.html', titulo="Editar Produto", produto=produto)

@produtos_bp.route('/produtos/excluir/<int:id>')
@login_required
def excluir_produto(id):
    produto = Produto.query.get_or_404(id)
    db.session.delete(produto)
    db.session.commit()
    flash('Produto excluído!', 'danger')
    return redirect(url_for('produtos.listar_produtos'))
