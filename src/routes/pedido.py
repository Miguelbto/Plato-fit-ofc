from flask import Blueprint, jsonify, request
import urllib.parse
from models.user import db
from models.marmita import Pedido, Marmita

pedido_bp = Blueprint('pedido', __name__)

def gerar_mensagem_whatsapp(pedido, marmita):
    """Gerar mensagem formatada para WhatsApp"""
    total = marmita.preco * pedido.quantidade
    
    mensagem = f"""🍽️ *NOVO PEDIDO - PLATÔ FIT*

👤 *Cliente:* {pedido.nome_cliente}
📱 *Telefone:* {pedido.telefone}
📍 *Endereço:* {pedido.endereco}

🥘 *Marmita:* {marmita.nome}
💰 *Preço unitário:* R$ {marmita.preco:.2f}
🔢 *Quantidade:* {pedido.quantidade}
💵 *Total:* R$ {total:.2f}

📝 *Observações:* {pedido.observacoes or 'Nenhuma observação'}

⏰ *Pedido realizado em:* {pedido.created_at.strftime('%d/%m/%Y às %H:%M')}

---
_Pedido #{pedido.id}_"""
    
    return mensagem

@pedido_bp.route('/pedidos', methods=['POST'])
def create_pedido():
    """Criar um novo pedido e gerar link do WhatsApp"""
    try:
        data = request.get_json()
        
        # Verificar se a marmita existe e está disponível
        marmita = Marmita.query.get(data['marmita_id'])
        if not marmita:
            return jsonify({
                'success': False,
                'message': 'Marmita não encontrada'
            }), 404
            
        if not marmita.disponivel:
            return jsonify({
                'success': False,
                'message': 'Marmita não está disponível'
            }), 400
        
        pedido = Pedido(
            nome_cliente=data['nome_cliente'],
            telefone=data['telefone'],
            endereco=data['endereco'],
            marmita_id=data['marmita_id'],
            quantidade=data.get('quantidade', 1),
            observacoes=data.get('observacoes', '')
        )
        
        db.session.add(pedido)
        db.session.commit()
        
        # Gerar mensagem do WhatsApp
        mensagem = gerar_mensagem_whatsapp(pedido, marmita)
        numero_whatsapp = "5511940619777"  # Número fornecido pelo usuário
        mensagem_encoded = urllib.parse.quote(mensagem)
        whatsapp_url = f"https://wa.me/{numero_whatsapp}?text={mensagem_encoded}"
        
        return jsonify({
            'success': True,
            'message': 'Pedido realizado com sucesso!',
            'data': pedido.to_dict(),
            'whatsapp_url': whatsapp_url
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Erro ao realizar pedido: {str(e)}'
        }), 500

@pedido_bp.route('/pedidos', methods=['GET'])
def get_pedidos():
    """Listar todos os pedidos (para administração)"""
    try:
        pedidos = Pedido.query.order_by(Pedido.created_at.desc()).all()
        return jsonify({
            'success': True,
            'data': [pedido.to_dict() for pedido in pedidos]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar pedidos: {str(e)}'
        }), 500

@pedido_bp.route('/pedidos/<int:pedido_id>', methods=['GET'])
def get_pedido(pedido_id):
    """Obter detalhes de um pedido específico"""
    try:
        pedido = Pedido.query.get_or_404(pedido_id)
        return jsonify({
            'success': True,
            'data': pedido.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar pedido: {str(e)}'
        }), 500

@pedido_bp.route('/pedidos/<int:pedido_id>/status', methods=['PUT'])
def update_status_pedido(pedido_id):
    """Atualizar status do pedido (para administração)"""
    try:
        data = request.get_json()
        pedido = Pedido.query.get_or_404(pedido_id)
        
        status_validos = ['pendente', 'confirmado', 'preparando', 'entregue', 'cancelado']
        if data['status'] not in status_validos:
            return jsonify({
                'success': False,
                'message': f'Status inválido. Use um dos seguintes: {", ".join(status_validos)}'
            }), 400
        
        pedido.status = data['status']
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Status do pedido atualizado com sucesso',
            'data': pedido.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Erro ao atualizar status do pedido: {str(e)}'
        }), 500

