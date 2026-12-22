# Zomato Chatbot – Zomi

## Project Overview
Zomi is an AI-powered conversational food assistant developed using Python, LangChain and OpenAI GPT-4o-mini. It helps users with food-related queries, restaurant recommendations, dietary preferences and information about Zomato features.

## Problem Statement
Customers often need assistance when exploring food options, choosing restaurants and understanding food preferences. This project aims to provide an AI-powered conversational assistant that understands user queries, maintains conversation history and offers helpful food-related responses.

## Key Features
- Restaurant recommendations based on cuisine, ratings, budget and location.
- Menu and dish suggestions.
- Dietary preference-based assistance.
- Information about Zomato features such as Gold/Pro, Zomato Pay and Hyperpure.
- Cuisine knowledge and nutritional guidance.
- Conversational memory to maintain context across interactions.

## Technologies Used
- Python
- LangChain
- OpenAI GPT-4o-mini
- ChatPromptTemplate
- ConversationBufferMemory
- Python-dotenv

## Project Files
- main.py – Main chatbot implementation.
- Zomato Chatbot.txt – System prompt and chatbot instructions.
- requirements.txt – Required Python libraries.
- .env – Example API key configuration.

## Installation & Usage
1. Install dependencies:
   pip install -r requirements.txt

2. Create a .env file and add your OpenAI API key.

3. Run the chatbot:
   python main.py

## Note
The chatbot does not connect to Zomato's live restaurant database or provide real-time order tracking.
