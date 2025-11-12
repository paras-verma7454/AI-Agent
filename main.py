import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.environ.get("GOOGLE_API_KEY")
model = "gemini-2.5-flash"
endpoint = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
headers = {"Content-Type": "application/json"}

def calculate_sum(a, b):
    return f"Sum is {a + b}"

def generate_content(contents, tools=None):
    data = {"contents": contents}
    if tools:
        data["tools"] = tools

    params = {"key": api_key}
    response = requests.post(endpoint, headers=headers, params=params, data=json.dumps(data))
    response.raise_for_status()
    return response.json()

sum_function_call = {
    "name": "sum",
    "description": "This tool is used to find the sum of 2 numbers",
    "parametersJsonSchema": {
      "type": "object",
      "properties":{
        "a": {
          "type":"number",
        },
        "b": {
          "type":"number",
        },
      },
      "required": ["a", "b"],
    },
}

# contents=[{"parts": [{"text": "Whats the sum of 2 and 3"}]}]
response = generate_content(
    contents=[{
        "role":"user",
        "parts":[{
            "text":"what is the sum of 2 and 3."
        }]
    }],
    tools=[{"functionDeclarations": [sum_function_call]}],
)

if not response:
    exit()

function_calls = response.get('candidates')[0].get('content', {}).get('parts', [])
# print(function_calls)
function_responses = []
for part in function_calls:
    if 'functionCall' in part:
        call = part['functionCall']
        # print(call)
        print(f"Executing: {call['name']} with args: {call['args']}")
        if call['name'] == 'sum':
            function_result = calculate_sum(call['args']['a'], call['args']['b'])
        else:
            function_result = 'Unknown function'

        function_responses.append({
            "functionResponse": {
                "name": call['name'],
                "response": {"result": function_result}
            }
        })

if function_responses:
    new_contents = [
        {"role": "user", "parts": [{"text": "Whats the sum of 2 and 3"}]},
        response['candidates'][0]['content'],
        {"role": "user", "parts": function_responses}
    ]
    final_result = generate_content(contents=new_contents)
    print(final_result.get('candidates', [{}])[0].get('content',{}).get('parts',[{}])[0].get('text'))
else:
    print(response.get('candidates', [{}])[0].get('content',{}).get('parts',[{}])[0].get('text'))