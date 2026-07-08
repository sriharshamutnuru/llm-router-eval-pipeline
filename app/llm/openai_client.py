from litellm import completion


def generate(prompt: str, model_name: str) -> str:
    response = completion(
        model=model_name,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content