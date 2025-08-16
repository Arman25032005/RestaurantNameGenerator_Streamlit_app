from secret_key import google_api_key
from langchain_google_genai.chat_models import ChatGoogleGenerativeAI
from langchain.chains import SequentialChain
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain

# Initialize Gemini LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash", 
    temperature=0.6,
    google_api_key=google_api_key
)

def generate_restaurant_name_and_items(cuisine):
    # Prompt for restaurant name
    prompt_template_name = PromptTemplate(
        input_variables=['cuisine'],
        template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for it."
    )
    name_chain = LLMChain(llm=llm, prompt=prompt_template_name, output_key="restaurant_name")

    # Prompt for menu items
    prompt_template_menu = PromptTemplate(
        input_variables=['restaurant_name'],
        template="Suggest some menu items for {restaurant_name}. Return them as a comma separated list."
    )
    food_items_chain = LLMChain(llm=llm, prompt=prompt_template_menu, output_key="menu_items")

    # Sequential chain
    chain = SequentialChain(
        chains=[name_chain, food_items_chain],
        input_variables=['cuisine'],
        output_variables=['restaurant_name', 'menu_items']
    )

    # Run the chain
    response = chain({'cuisine': cuisine})
    return response
if __name__ =="__main__":
    print(generate_restaurant_name_and_items("Italian"))
