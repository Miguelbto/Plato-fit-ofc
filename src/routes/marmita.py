from flask import Blueprint, jsonify, request
from models.user import db
from models.marmita import Marmita

marmita_bp = Blueprint('marmita', __name__)

@marmita_bp.route('/marmitas', methods=['GET'])
def get_marmitas():
    """Listar todas as marmitas disponíveis"""
    try:
        marmitas = Marmita.query.filter_by(disponivel=True).all()
        return jsonify({
            'success': True,
            'data': [marmita.to_dict() for marmita in marmitas]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar marmitas: {str(e)}'
        }), 500

@marmita_bp.route('/marmitas/<int:marmita_id>', methods=['GET'])
def get_marmita(marmita_id):
    """Obter detalhes de uma marmita específica"""
    try:
        marmita = Marmita.query.get_or_404(marmita_id)
        return jsonify({
            'success': True,
            'data': marmita.to_dict()
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar marmita: {str(e)}'
        }), 500

@marmita_bp.route('/marmitas', methods=['POST'])
def create_marmita():
    """Criar uma nova marmita (para administração)"""
    try:
        data = request.get_json()
        
        marmita = Marmita(
            nome=data['nome'],
            descricao=data['descricao'],
            preco=data['preco'],
            imagem_url=data.get('imagem_url'),
            categoria=data['categoria'],
            disponivel=data.get('disponivel', True)
        )
        
        db.session.add(marmita)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Marmita criada com sucesso',
            'data': marmita.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Erro ao criar marmita: {str(e)}'
        }), 500

@marmita_bp.route('/marmitas/categoria/<categoria>', methods=['GET'])
def get_marmitas_por_categoria(categoria):
    """Listar marmitas por categoria"""
    try:
        marmitas = Marmita.query.filter_by(categoria=categoria, disponivel=True).all()
        return jsonify({
            'success': True,
            'data': [marmita.to_dict() for marmita in marmitas]
        }), 200
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Erro ao buscar marmitas por categoria: {str(e)}'
        }), 500

