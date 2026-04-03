from quart import Blueprint, jsonify

first_bp = Blueprint('first', __name__, url_prefix='/first')

@first_bp.route('/')
async def first():
    return jsonify({'msg': 'It worked!'})