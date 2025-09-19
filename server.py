from flask import Flask, request, jsonify
from flask_cors import CORS
from chattyChad import getchadsOpinion, getchadsExtremeOpinion
# from susan import getSusansOpinion, getSusansExtremeOpinion, getSusansOpinionCarsSalesman
# from susan import getSusansShortOpinion
from susan import getSusansOpinion, getSusansShortOpinion

app = Flask(__name__)
CORS(app)  # Allows Unity/localhost to connect

@app.route('/process', methods=['POST'])
def process():
    data = request.get_json()

    user_input = data.get('input', '')
    context = data.get('context', [])
    response = getchadsOpinion(user_input, context)
    # response = getchadsExtremeOpinion(user_input, context)

    print(response)
    return jsonify({
        "response": response,
        "context": context
    })

@app.route('/james', methods=['POST'])
def handleJames():
    data = request.get_json()

    user_input = data.get('input', '')
    context = data.get('context', [])
    response = getchadsOpinion(user_input, context)
    # response = getchadsExtremeOpinion(user_input, context)

    print(response)
    return jsonify({
        "response": response,
        "context": context
    })

@app.route('/susan', methods=['POST'])
def susan():
    data = request.get_json()
    user_input = data.get('input', '')
    context = data.get('context', [])
    response = getSusansOpinion(user_input, context)
    # response = getSusansOpinionCarsSalesman(user_input, context)
    
    # response = getSusansExtremeOpinion(user_input, context)
    
    print(response)
    return jsonify({
        "response": response,
        "context": context
    })

@app.route('/susanShort', methods=['POST'])
def susanShort():
    data = request.get_json()
    user_input = data.get('input', '')
    context = data.get('context', [])
    response = getSusansShortOpinion(user_input, context)

    print(response)
    return jsonify({
        "response": response,
        "context": context
    })


if __name__ == '__main__':
    app.run(port=5005)
