from agents.review_agent import classify_review

def load_template():
    with open("../prompts/classifier.txt") as f:
        return f.read()

if __name__ == "__main__":
    template = load_template()
    
    review = "The product quality is amazing!"
    
    result = classify_review(review, template)
    
    print("Final Output:", result)