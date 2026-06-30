import argparse
import os
from google.genai import Client, types

from prompts import system_prompt
from call_function import available_functions, call_function


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("user_prompt", type=str)
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    client = Client(api_key=os.getenv("GEMINI_API_KEY"))

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.user_prompt)]
        )
    ]

    for _ in range(20):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions],
                temperature=0
            ),
        )

        if response.candidates:
            for c in response.candidates:
                messages.append(c.content)

        if response.function_calls:
            function_results = []

            for function_call in response.function_calls:
                result = call_function(function_call, args.verbose)
                function_results.append(result.parts[0])

            messages.append(
                types.Content(role="user", parts=function_results)
            )
            continue

        print(response.text)
        return

    print("Error: max iterations reached without final response")


if __name__ == "__main__":
    main()
