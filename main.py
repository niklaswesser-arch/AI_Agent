import os
import sys
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

system_prompt= """
You are a helpful AI coding agent with access to the file system and Python execution.

You can perform the following operations using your tools:
- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

INSTRUCTIONS:
1. If the user reports a bug or unexpected behavior, use your tools to investigate the relevant code files.
2. Once you identify the issue, use the 'write_file' tool to fix the code.
3. After fixing, you may optionally run the code again to verify the fix.
4. Finally, provide a clear text response to the user explaining what was wrong and how you fixed it.

Do NOT simply say you cannot answer math questions. If a calculation seems wrong, assume there is a bug in the code you have access to and find it.
All paths you provide should be relative to the working directory.
"""
def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    config = types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=system_prompt
    )

    max_iterations = 20
    final_response_found = False

    for i in range(max_iterations):
        if args.verbose:
            print(f"\n--- Iteration {i+1}/{max_iterations} ---")

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash", 
                contents=messages,
                config=config
            )
        except Exception as e:
            print(f"Error calling model: {e}")
            sys.exit(1)

        if not response.candidates:
            print("Error: No candidates returned from model.")
            sys.exit(1)

        for candidate in response.candidates:
            messages.append(candidate.content)

        function_calls = []
        
        if hasattr(response, 'function_calls') and response.function_calls:
            function_calls = response.function_calls
        elif hasattr(candidate, 'content') and candidate.content:
            for part in candidate.content.parts:
                if hasattr(part, 'function_call') and part.function_call:
                    function_calls.append(part.function_call)

        if function_calls:
            function_responses_parts = []
            
            for function_call in function_calls:
                result_content = call_function(function_call, verbose=args.verbose)
                
                if not result_content.parts:
                    raise Exception("Function call result has no parts.")
                
                first_part = result_content.parts[0]
                if not hasattr(first_part, 'function_response') or first_part.function_response is None:
                    raise Exception("Function call result part has no function_response.")
                
                func_resp_obj = first_part.function_response
                if not hasattr(func_resp_obj, 'response') or func_resp_obj.response is None:
                    raise Exception("Function response object has no response data.")

                function_responses_parts.append(first_part)
                
                if args.verbose:
                    res_data = func_resp_obj.response
                    res_str = str(res_data)
                    if len(res_str) > 200:
                        res_str = res_str[:200] + "... [truncated]"
                    print(f"-> {res_str}")

            messages.append(types.Content(role="tool", parts=function_responses_parts))
            
            continue

        else:
            final_text = ""
            if hasattr(candidate, 'text') and candidate.text:
                final_text = candidate.text
            elif hasattr(candidate, 'content') and candidate.content:
                for part in candidate.content.parts:
                    if hasattr(part, 'text') and part.text:
                        final_text += part.text
            
            if final_text:
                print("\nFinal response:")
                print(final_text)
                final_response_found = True
                break 
            else:
                print("Model returned no function calls and no text.")
                break

    if not final_response_found:
        print(f"\nError: Maximum iterations ({max_iterations}) reached without a final response.")
        print("The agent might be stuck in a loop or unable to complete the task.")
        sys.exit(1)

if __name__ == "__main__":
    main()
