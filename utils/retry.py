def retry_with_validation(prompt, llm, validator, max_attempts=3):
    for attempt in range(max_attempts):
        response = llm(prompt)
        
        if validator(response):
            return response
        
        prompt += "\nIMPORTANT: Return only one word from [Positive, Negative, Neutral]"
    
    return "ERROR"