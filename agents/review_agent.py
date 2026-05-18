from app.llm import call_llm
from validators.classifier_validator import validate_label
from utils.retry import retry_with_validation

def classify_review(review, template):
    prompt = template.replace("{text}", review)
    
    result = retry_with_validation(
        prompt,
        call_llm,
        validate_label
    )
    
    return result