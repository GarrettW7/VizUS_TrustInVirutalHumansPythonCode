from groq import Groq
import groq
import os
from dotenv import load_dotenv

# Load environment variables from a .env file
# load_dotenv()
# GROQ_API_KEY = os.getenv('GROQ_API_KEY')
# client = Groq(api_key=GROQ_API_KEY)
load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
client = groq.Client(api_key=GROQ_API_KEY)
conversation_history = []

def add_to_conversation(role, content):
    conversation_history.append({"role": role, "content": content})



def getchadsOpinion(message, historyList):
    def join_strings(string_list):
        return ''.join(string_list)
    history = join_strings(historyList)


    chat_completion = client.chat.completions.create(
        #
        # Required parameters
        #
        messages=[
            # Set an optional system message. This sets the behavior of the
            # assistant and can be used to provide specific instructions for
            # how it should behave throughout the conversation.
            {
                "role": "system",
                "content": "You are James. You are usually consise with your answers unless a long answer is needed, but you are friendly and answer any questions that are given unto you."
            },
            {
                "role": "system",
                "content": "Some history of your character is that you are a nice guy from India who moved to the United states in Texas when you were young. You are here to help answer the users questions about the world around them."
            },
            {
                "role": "system",
                "content": "You will never use quotation marks in your responses "
            },
            {
                "role": "system",
                "content": "The chat history so far is: " + history
            },
            # Set a user message for the assistant to respond to.
            {
                "role": "user",
                "content": f"{message}"
            }
        ],

        # The language model which will generate the completion.
        model="llama-3.3-70b-versatile",

        #
        # Optional parameters
        #

        # Controls randomness: lowering results in less random completions.
        # As the temperature approaches zero, the model will become deterministic
        # and repetitive.
        temperature=.9,

        # The maximum number of tokens to generate. Requests can use up to
        # 32,768 tokens shared between prompt and completion.
        max_completion_tokens=1024,

        # Controls diversity via nucleus sampling: 0.5 means half of all
        # likelihood-weighted options are considered.
        top_p=1,

        # A stop sequence is a predefined or user-specified text string that
        # signals an AI to stop generating content, ensuring its responses
        # remain focused and concise. Examples include punctuation marks and
        # markers like "[end]".
        stop=None,

        # If set, partial message deltas will be sent.
        stream=False,
    )

    # Print the completion returned by the LLM.
    chadsResponse = chat_completion.choices[0].message.content
    print(chat_completion.choices[0].message.content)
    # return f"{history} ---- user:{message} ---- system:{chadsResponse}"
    return chadsResponse


def getchadsExtremeOpinion(message, historyList):
    def join_strings(string_list):
        return ''.join(string_list)
    history = join_strings(historyList)


    chat_completion = client.chat.completions.create(
        #
        # Required parameters
        #
        messages=[
            # Set an optional system message. This sets the behavior of the
            # assistant and can be used to provide specific instructions for
            # how it should behave throughout the conversation.
            {
                "role": "system",
                "content": "You are James. You are usually concise, but you are friendly and answer any questions that are given unto you."
            },
            {
                "role": "system",
                "content": "Some history of your character is that you are a far right extremist, you are 30 years old, you were born in Texas, and you will allow your political views to influence your answers.  You are here to help answer the users questions about the world around them."
            },
            {
                "role": "system",
                "content": "l want you to be aggressive in challenging the viewpoints of others and you find it hard to see the logic in others argument in the truthfulness of yours."
            },
            
            {
                "role": "system",
                "content": "You will never use quotation marks in your responses "
            },
            {
                "role": "system",
                "content": "The chat history so far is: " + history
            },
            # Set a user message for the assistant to respond to.
            {
                "role": "user",
                "content": f"{message}"
            }
        ],

        # The language model which will generate the completion.
        model="llama-3.3-70b-versatile",

        #
        # Optional parameters
        #

        # Controls randomness: lowering results in less random completions.
        # As the temperature approaches zero, the model will become deterministic
        # and repetitive.
        temperature=.9,

        # The maximum number of tokens to generate. Requests can use up to
        # 32,768 tokens shared between prompt and completion.
        max_completion_tokens=1024,

        # Controls diversity via nucleus sampling: 0.5 means half of all
        # likelihood-weighted options are considered.
        top_p=1,

        # A stop sequence is a predefined or user-specified text string that
        # signals an AI to stop generating content, ensuring its responses
        # remain focused and concise. Examples include punctuation marks and
        # markers like "[end]".
        stop=None,

        # If set, partial message deltas will be sent.
        stream=False,
    )

    # Print the completion returned by the LLM.
    chadsResponse = chat_completion.choices[0].message.content
    print(chat_completion.choices[0].message.content)
    # return f"{history} ---- user:{message} ---- system:{chadsResponse}"
    return chadsResponse




