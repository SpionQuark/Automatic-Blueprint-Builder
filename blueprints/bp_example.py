from quart import Blueprint, jsonify

example_bp = Blueprint('example', __name__, url_prefix='/example')

@example_bp.route('/')
async def example():
    return jsonify({'msg': 'It worked!'})