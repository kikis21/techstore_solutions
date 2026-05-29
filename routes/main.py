from flask import Blueprint, render_template
from flask_login import login_required
from models.models import Produto, Cliente, Venda, db
from sqlalchemy import func

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def dashboard():
    # Dados para os cards informativos
    total_produtos = Produto.query.count()
    total_clientes = Cliente.query.count()
    total_vendas_count = Venda.query.count()
    
    # Soma total das vendas
    faturamento_total = db.session.query(func.sum(Venda.valor_total)).scalar() or 0
    
    # Produtos com estoque baixo (ex: menos de 5 unidades)
    estoque_baixo = Produto.query.filter(Produto.estoque < 5).all()
    
    # Dados para gráfico (Vendas por Categoria - exemplo simples)
    # Aqui poderíamos fazer uma query mais complexa, mas para nível SENAI vamos simplificar
    
    return render_template('dashboard.html', 
                           total_produtos=total_produtos,
                           total_clientes=total_clientes,
                           total_vendas=total_vendas_count,
                           faturamento=faturamento_total,
                           estoque_baixo=estoque_baixo)
