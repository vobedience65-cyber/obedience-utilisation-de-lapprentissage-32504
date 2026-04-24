import openai

def generate_hyper_personalized_hook(lead_data, product_value_prop):
    client = openai.OpenAI(api_key='YOUR_API_KEY')
    
    system_prompt = "You are a world-class sales engineer. Write a 1-sentence cold email opening. No fluff, no generic greetings, no 'I noticed'. Be direct and specific based on the lead's data."
    user_prompt = f"Lead Profile: {lead_data}. Value Prop: {product_value_prop}. Create a hook that connects their specific recent achievement to our value."

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        temperature=0.7,
        max_tokens=60
    )
    return response.choices[0].message.content

# Example Usage
lead = "CEO of TechFlow, recently published an article on reducing churn by 20% using predictive analytics."
prop = "We provide AI-driven retention tools for SaaS."
print(f"Generated Hook: {generate_hyper_personalized_hook(lead, prop)}")