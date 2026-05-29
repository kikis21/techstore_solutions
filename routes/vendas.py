from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required
from models.models import db, Venda, Produto, Cliente

vendas_bp = Blueprint('vendas', __name__)

@vendas_bp.route('/vendas')
@login_required
def listar_vendas():
    vendas = Venda.query.order_by(Venda.data_venda.desc()).all()
    return render_template('vendas/listar.html', vendas=vendas)

@vendas_bp.route('/vendas/nova', methods=['GET', 'POST'])
@login_required
def nova_venda():
    if request.method == 'POST':
        cliente_id = int(request.form.get('cliente_id'))
        produto_id = int(request.form.get('produto_id'))
        quantidade = int(request.form.get('quantidade'))
        
        produto = Produto.query.get(produto_id)
        
        if produto.estoque < quantidade:
            flash(f'Estoque insuficiente! Apenas {produto.estoque} unidades disponíveis.', 'warning')
            return redirect(url_for('vendas.nova_venda'))
            
        valor_total = produto.preco * quantidade
        
        # Registra a venda
        venda = Venda(
            cliente_id=cliente_id,
            produto_id=produto_id,
            quantidade=quantidade,
            valor_total=valor_total
        )
        
        # Atualiza o estoque
        produto.estoque -= quantidade
        
        db.session.add(venda)
        db.session.commit()
        
        flash('Venda registrada com sucesso!', 'success')
        return redirect(url_for('vendas.listar_vendas'))
        
    clientes = Cliente.query.all()
    produtos = Produto.query.filter(Produto.estoque > 0).all()
    return render_template('vendas/form.html', clientes=clientes, produtos=produtos)
