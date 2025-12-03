import anthropic
import os
from dotenv import load_dotenv
from typing import List

load_dotenv()
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


class StreamingAnalyzer:
    def __init__(self):
        self.client = client
        self.model = "claude-sonnet-4-20250514"
    
    def research_agent_streaming(self, company_name: str, focus_areas: List[str]) -> str:
        """
        Research agent with streaming output
        """
        prompt = f"""You are a business research analyst. Research: {company_name}
        
Focus on: {', '.join(focus_areas)}"""
        research_text = ""
        
        with self.client.messages.stream(
            model=self.model,
            max_tokens=3000,
            system="You are an expert business analyst.",
            messages=[{"role": "user", "content": prompt}]
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
                research_text += text
        
        print("\n")
        return research_text


if __name__ == "__main__":
    analyzer = StreamingAnalyzer()
    result = analyzer.research_agent_streaming("Shopify", ["Product features", "Pricing"])
