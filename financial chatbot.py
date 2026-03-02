import pandas as pd
import flask as fl  

df=pd.read_csv(r'C:\Users\PC\Downloads\financ-report.csv')

def simple_chatbot(user_query):
    if user_query=="What was Microsoft total revenue in 2025?" :
        value = df[(df["Company Name"]=="Microsoft") & (df.Year==2025)]["Total Revenue"].values[0]
        return f"Microsoft total revenue in 2025 was {value} million dollars."
    elif user_query=="What was Apple net income in 2025?" :
        value = df[(df["Company Name"]=="Apple") & (df.Year==2025)]["Net Income"].values[0]
        return f"Apple net income in 2025 was {value} million dollars."
    elif user_query=="What was Tesla operating cash flow in 2024?" :
        value = df[(df["Company Name"]=="Tesla") & (df.Year==2024)]["Cash flow from operating activities"].values[0]
        return f"Tesla operating cash flow in 2024 was {value} million dollars."
    elif user_query=="How did Microsoft revenue change from 2024 to 2025?" :
        revenue_2024 = df[(df["Company Name"]=="Microsoft") & (df.Year==2024)]["Total Revenue"].values[0]
        revenue_2025 = df[(df["Company Name"]=="Microsoft") & (df.Year==2025)]["Total Revenue"].values[0]
        change = revenue_2025 - revenue_2024
        return f"Microsoft revenue changed by {change} million dollars from 2024 to 2025."
    elif user_query=="Which company had the highest net income in 2025?" :
        value = df[df.Year==2025].sort_values(by="Net Income", ascending=False).iloc[0]
        return f"The company with the highest net income in 2025 was {value['Company Name']} with {value['Net Income']} million dollars."
    else:
        return "Sorry, I don't have the information for that query."
    
print("Financial Chatbot Prototype")
print("Type your question (or 'exit' to quit):")

while True:
    user_input = input("> ")
    if user_input.lower() == "exit":
        break
    print(simple_chatbot(user_input))
