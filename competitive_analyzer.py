import anthropic
import os
from dotenv import load_dotenv
from typing import List, Dict
import json
load_dotenv()
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
class CompetitiveAnalyzer:
    def __init__(self):
        self.client = client
        self.model = "claude-sonnet-4-20250514"
    
    def research_agent(self, company_name: str, focus_areas: List[str]) -> str:
        """
        Research agent: Gathers information about competitors
        """
        prompt = f"""You are a business research analyst. Research the company: {company_name}
Focus on these areas:
{chr(10).join(f"- {area}" for area in focus_areas)}
Provide detailed findings with specific data points, recent news, and strategic moves.
Format as structured sections."""
        message = self.client.messages.create(
            model=self.model,
            max_tokens=3000,
            system="You are an expert business analyst specializing in competitive intelligence. Provide factual, data-driven insights.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def analysis_agent(self, research_data: str, our_company: str) -> str:
        """
        Analysis agent: Processes research and identifies insights
        """
        prompt = f"""Analyze this competitive research for {our_company}:
{research_data}
Provide:
1. Key competitive threats
2. Opportunities we can exploit
3. Strategic recommendations
4. Feature gaps analysis
Be specific and actionable."""
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2500,
            system="You are a strategic analyst. Synthesize information into clear, actionable insights with specific recommendations.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def report_agent(self, analysis: str, format_type: str = "executive") -> str:
        """
        Report agent: Creates polished deliverable
        """
        prompt = f"""Create a {format_type} report from this analysis:
{analysis}
Format as a professional document with:
- Executive summary
- Key findings
- Strategic recommendations
- Next steps
Use clear headings and bullet points."""
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system="You are an expert business writer. Create clear, concise, executive-ready reports.",
            messages=[{"role": "user", "content": prompt}]
        )
        
        return message.content[0].text
    
    def run_full_analysis(self, competitor: str, our_company: str, focus_areas: List[str]) -> Dict:
        """
        Orchestrate all agents in sequence
        """
        print(f"🔍 Research Agent: Gathering data on {competitor}...")
        research = self.research_agent(competitor, focus_areas)
        
        print(f"🧠 Analysis Agent: Processing insights...")
        analysis = self.analysis_agent(research, our_company)
        
        print(f"📊 Report Agent: Creating deliverable...")
        report = self.report_agent(analysis)
        
        return {
            "research": research,
            "analysis": analysis,
            "report": report
        }

    tools = [
        {
            "name": "web_search",
            "description": "Search the web for current information about companies, products, or market data",
            "input_schema": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query"
                    }
                },
                "required": ["query"]
            }
        }
    ]

    def research_with_tools(self, company_name: str):
        """
        Research agent that can use web search
        """
        message = self.client.messages.create(
            model=self.model,
            max_tokens=4000,
            tools=self.tools,
            messages=[{
                "role": "user", 
                "content": f"Research {company_name}'s latest products and market position. Use web search if needed."
            }]
        )
        
        # Handle tool calls (implement web search function)
        if message.stop_reason == "tool_use":
            tool_use = next(block for block in message.content if block.type == "tool_use")
            print(f"🔎 Claude wants to search: {tool_use.input['query']}")
            # Implement actual web search here

    def analysis_with_caching(self, competitor_data: str, our_company: str):
        """
        Use prompt caching for repeated analysis with same context
        """
        # Mark long competitor data for caching
        message = self.client.messages.create(
            model=self.model,
            max_tokens=2000,
            system=[
                {
                    "type": "text",
                    "text": "You are a strategic business analyst.",
                    "cache_control": {"type": "ephemeral"}
                }
            ],
            messages=[{
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": f"Competitor research data:\n\n{competitor_data}",
                        "cache_control": {"type": "ephemeral"}
                    },
                    {
                        "type": "text",
                        "text": f"Analyze for {our_company} and provide recommendations."
                    }
                ]
            }]
        )
        
        return message.content[0].text

def main():
    analyzer = CompetitiveAnalyzer()
    
    # Example: Amazon analyzing a competitor
    competitor = input("Enter competitor name: ") or "Shopify"
    our_company = input("Enter your company name: ") or "Amazon"
    
    focus_areas = [
        "Product features and capabilities",
        "Pricing and business model",
        "Technology stack",
        "Market positioning",
        "Recent product launches",
        "Customer reviews and pain points"
    ]
    
    results = analyzer.run_full_analysis(competitor, our_company, focus_areas)
    
    # Save outputs
    with open(f"competitive_analysis_{competitor.lower()}.md", "w") as f:
        f.write(f"# Competitive Analysis: {competitor}\n\n")
        f.write("## Research Findings\n\n")
        f.write(results["research"])
        f.write("\n\n## Strategic Analysis\n\n")
        f.write(results["analysis"])
        f.write("\n\n## Executive Report\n\n")
        f.write(results["report"])
    
    print(f"\n✅ Analysis saved to competitive_analysis_{competitor.lower()}.md")
    
    # Save as JSON for further processing
    with open(f"competitive_analysis_{competitor.lower()}.json", "w") as f:
        json.dump(results, f, indent=2)
if __name__ == "__main__":
    main()
