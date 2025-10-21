from flask import Blueprint, jsonify, request
from models.user import db
from models.marmita import Mensagem

mensagem_bp = Blueprint('mensagem', __name__)

@mensagem_bp.route('/mensagens', methods=['POST'])
def create_mensagem():
    """Criar uma nova mensagem de contato"""
    try:
        data = request.get_json()
        
        mensagem = Mensagem(
            nome=data['nome'],
            email=data['email'],
            telefone=data.get('telefone', ''),
            assunto=data['assunto'],
            mensagem=data['mensagem']
        )
        
        db.session.add(mensagem)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Mensagem enviada com sucesso! Retornaremos o contato em breve.',
            'data': mensagem.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Erro ao enviar mensagem: {str(e)}'
        }), 500

@mensagem_bp.route('/mensagens', methods=['GET'])
def get_mensagens():
    """Listar todas as mensagens (para administração)"""
    try:
        mensagens = Mensagem.query.order_by(Mensagem.created_at.desc()).all()
        return jsonify({
            'success': True,
            'data': [mensagem.to_dict() for mensagem in mensagens]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar mensagens: {str(e)}'
        }), 500

@mensagem_bp.route('/mensagens/<int:mensagem_id>', methods=['GET'])
def get_mensagem(mensagem_id):
    """Obter detalhes de uma mensagem específica"""
    try:
        mensagem = Mensagem.query.get_or_404(mensagem_id)
        return jsonify({
            'success': True,
            'data': mensagem.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar mensagem: {str(e)}'
        }), 500

