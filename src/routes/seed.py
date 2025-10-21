from flask import Blueprint, jsonify
from models.user import db
from models.marmita import Marmita

seed_bp = Blueprint('seed', __name__)

@seed_bp.route('/seed', methods=['POST'])
def seed_database():
    """Popular o banco de dados com marmitas de exemplo"""
    try:
        # Verificar se já existem marmitas
        if Marmita.query.count() > 0:
            return jsonify({
                'success': False,
                'message': 'Banco de dados já possui marmitas cadastradas'
            }), 400
        
        # Marmitas de exemplo para Platô Fit Meal Prep
        marmitas_exemplo = [
            {
                'nome': 'Frango Grelhado com Batata Doce',
                'descricao': 'Peito de frango grelhado temperado com ervas, acompanhado de batata doce assada e brócolis no vapor. Rica em proteínas e carboidratos complexos.',
                'preco': 18.90,
                'categoria': 'Proteína Animal',
                'imagem_url': '/static/images/frango-batata-doce.jpg'
            },
            {
                'nome': 'Salmão com Quinoa e Legumes',
                'descricao': 'Filé de salmão grelhado com quinoa tricolor e mix de legumes refogados. Fonte de ômega-3 e proteínas de alta qualidade.',
                'preco': 24.90,
                'categoria': 'Proteína Animal',
                'imagem_url': '/static/images/salmao-quinoa.jpg'
            },
            {
                'nome': 'Carne Magra com Arroz Integral',
                'descricao': 'Carne bovina magra refogada com cebola, arroz integral e feijão preto. Combinação perfeita de proteínas e fibras.',
                'preco': 21.90,
                'categoria': 'Proteína Animal',
                'imagem_url': '/static/images/carne-arroz-integral.jpg'
            },
            {
                'nome': 'Bowl Vegano de Grão-de-Bico',
                'descricao': 'Grão-de-bico temperado com curry, acompanhado de arroz de couve-flor, abacate e tomate cereja. 100% vegetal e nutritivo.',
                'preco': 16.90,
                'categoria': 'Vegano',
                'imagem_url': '/static/images/bowl-grao-bico.jpg'
            },
            {
                'nome': 'Tofu Grelhado com Vegetais',
                'descricao': 'Tofu marinado e grelhado com abobrinha, berinjela e pimentão. Acompanha arroz integral e molho de tahine.',
                'preco': 17.90,
                'categoria': 'Vegano',
                'imagem_url': '/static/images/tofu-vegetais.jpg'
            },
            {
                'nome': 'Omelete Fitness com Aveia',
                'descricao': 'Omelete de claras com aveia, espinafre e tomate. Acompanha salada verde e batata doce. Ideal para o café da manhã.',
                'preco': 14.90,
                'categoria': 'Low Carb',
                'imagem_url': '/static/images/omelete-fitness.jpg'
            },
            {
                'nome': 'Salada de Atum com Abacate',
                'descricao': 'Atum em água com abacate, rúcula, tomate cereja e nozes. Temperado com azeite extra virgem e limão.',
                'preco': 19.90,
                'categoria': 'Low Carb',
                'imagem_url': '/static/images/salada-atum.jpg'
            },
            {
                'nome': 'Wrap de Peru com Hummus',
                'descricao': 'Tortilla integral com peito de peru, hummus, alface, tomate e pepino. Lanche saudável e prático.',
                'preco': 13.90,
                'categoria': 'Lanche',
                'imagem_url': '/static/images/wrap-peru.jpg'
            }
        ]
        
        for marmita_data in marmitas_exemplo:
            marmita = Marmita(**marmita_data)
            db.session.add(marmita)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Banco de dados populado com {len(marmitas_exemplo)} marmitas de exemplo'
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'message': f'Erro ao popular banco de dados: {str(e)}'
        }), 500

